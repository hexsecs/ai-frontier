"""Publish only trusted dated briefing PRs, from the checked-out current main."""
import datetime as dt
import json
import os
import re
import subprocess

from scripts.premerge_authorize import authorize, controlled_merge, gh, snapshot

REPO = "hexsecs/ai-frontier"
OWNER = 89217603
RULESET = 28080006
# Confirmed separately with the ruleset-write-capable owner's read endpoint:
# this version has no bypass actors. Runtime Actions reads can redact that list.
RULESET_VERIFIED_UPDATE = dt.datetime.fromisoformat("2026-12-03T08:22:26.440+00:00")
CHECKS = {("lint", 15368), ("mining-audit", 15368)}
BRANCH = re.compile(r"ingest/briefing-(\d{4}-\d{2}-\d{2})")
SHA = re.compile(r"[0-9a-f]{40}")
CATEGORIES = ("projects", "benchmarks", "case-studies", "workflows", "domains",
              "concepts", "techniques", "evaluations", "signals", "experiments",
              "topics", "presentations")
CANONICAL = re.compile(r"wiki/(?:" + "|".join(CATEGORIES)
                       + r")/[a-z0-9][a-z0-9-]*\.md")


class NotEligible(RuntimeError):
    """A PR or a live protection does not permit publication."""


def identity(pr):
    match = BRANCH.fullmatch(pr["head"]["ref"])
    if (not match or pr["user"]["id"] != OWNER or pr["user"]["type"] != "User"
            or pr["head"]["repo"]["full_name"] != REPO
            or pr["base"]["repo"]["full_name"] != REPO or pr["base"]["ref"] != "main"
            or pr["state"] != "open" or pr["draft"] is not False
            or pr["auto_merge"] is not None):
        raise NotEligible("Not a ready, owner-authored, same-repository dated briefing PR")
    day = match[1]
    try:
        dt.date.fromisoformat(day)
    except ValueError as error:
        raise NotEligible("Invalid briefing date") from error
    return day


def verify_submission(day, head, comments):
    marker = f"<!-- ai-frontier-briefing-ready:v1 date={day} head={head} -->"
    if not any(c["user"]["id"] == OWNER and c["user"]["type"] == "User"
               and c["created_at"] == c["updated_at"]
               and marker in c["body"].splitlines() for c in comments if c.get("user")):
        raise NotEligible("No unedited trusted submission for this exact date and head")


def verify_native(repo, details, rules):
    if (repo["full_name"] != REPO or repo["default_branch"] != "main"
            or repo["allow_auto_merge"] is not False or repo["allow_squash_merge"] is not True):
        raise NotEligible("Unexpected merge settings or unavailable repository settings")
    if details["enforcement"] != "active" or details["id"] != RULESET:
        raise NotEligible("Protected Main ruleset not active")
    # GitHub can omit bypass_actors for non-admin tokens, so absence is not
    # evidence of no bypass. If disclosed, reject a nonempty list.
    try:
        updated = dt.datetime.fromisoformat(details.get("updated_at", ""))
    except (TypeError, ValueError) as error:
        raise NotEligible("Cannot confirm the audited Protected Main revision") from error
    if updated != RULESET_VERIFIED_UPDATE:
        raise NotEligible("Protected Main was edited; re-audit bypass and rules before resuming")
    if ("bypass_actors" in details and details["bypass_actors"] != []
            or details.get("current_user_can_bypass", "never") != "never"):
        raise NotEligible("Protected Main ruleset discloses bypass actors")
    rules = [r for r in rules if r.get("ruleset_id") == RULESET]
    guards = [r["parameters"] for r in rules if r["type"] == "pull_request"]
    status = [r["parameters"] for r in rules if r["type"] == "required_status_checks"]
    if not any(p["dismiss_stale_reviews_on_push"] is True
               and p["required_review_thread_resolution"] is True
               and "squash" in p["allowed_merge_methods"] for p in guards):
        raise NotEligible("Missing native stale approval, thread or PR merge enforcement")
    if not any(p["strict_required_status_checks_policy"] is True
               and CHECKS <= {(c["context"], c.get("integration_id"))
                              for c in p["required_status_checks"]} for p in status):
        raise NotEligible("Missing strict, GitHub Actions-bound lint and mining-audit")


def verify_files(day, files, count, tree):
    if not 2 <= count <= 75 or len(files) != count or tree["truncated"] is not False:
        raise NotEligible("Incomplete or oversized file evidence")
    modes = {obj["path"]: (obj["mode"], obj["type"]) for obj in tree["tree"]}
    index = "wiki/briefings/index.md"
    article = f"wiki/briefings/{day[:4]}/{day[5:7]}/{day}.md"
    paths = {file["filename"]: file for file in files}
    if len(paths) != count or paths.get(article, {}).get("status") != "added":
        raise NotEligible("Must add exactly one new dated briefing")
    if paths.get(index, {}).get("status") != "modified":
        raise NotEligible("Must update the briefing index")
    patch = paths[index].get("patch", "")
    # Never remove or replace historical archive entries in unattended mode.
    added = [line[1:] for line in patch.splitlines()
             if line.startswith("+") and not line.startswith("+++")]
    url = f"./{day[:4]}/{day[5:7]}/{day}.md"
    entry = re.compile(r"- \[" + day + r"\]\(" + re.escape(url) + r"\)(?:\s.*)?")
    if (len([line for line in added if entry.fullmatch(line)]) != 1
            or any(line.strip() and not entry.fullmatch(line) for line in added)
            or any(line.startswith("-") and line[1:].strip() for line in patch.splitlines())):
        raise NotEligible("Index may only append/insert one dated link and blank lines")
    for path, file in paths.items():
        if (file["status"] not in ("added", "modified") or file.get("previous_filename")
                or modes.get(path) != ("100644", "blob")
                or (path not in (index, article) and not CANONICAL.fullmatch(path))):
            raise NotEligible("Changes outside the allowed regular wiki Markdown scope")


def list_pages(endpoint):
    pages = gh("api", "--paginate", "--slurp", endpoint)
    if not isinstance(pages, list) or not pages or any(not isinstance(p, list) for p in pages):
        raise RuntimeError("Incomplete paginated GitHub response")
    return [row for page in pages for row in page]


def trusted_snapshot(repo, number, checkout):
    root = f"repos/{repo}"
    pr = gh("api", f"{root}/pulls/{number}")
    day = identity(pr)
    head = pr["head"]["sha"]
    if not SHA.fullmatch(head):
        raise NotEligible("Invalid PR head")
    verify_native(gh("api", root), gh("api", f"{root}/rulesets/{RULESET}"),
                  list_pages(f"{root}/rules/branches/main?per_page=100"))
    if pr["base"]["sha"] != checkout:
        raise NotEligible("Controller checkout does not match current PR base")
    comparison = gh("api", f"{root}/compare/{checkout}...{head}?per_page=1")
    if comparison["status"] != "ahead" or comparison["merge_base_commit"]["sha"] != checkout:
        raise NotEligible("Briefing head must contain current main")
    verify_submission(day, head, list_pages(f"{root}/issues/{number}/comments?per_page=100"))
    verify_files(day, comparison["files"], pr["changed_files"],
                 gh("api", f"{root}/git/trees/{head}?recursive=1"))
    approved = snapshot(repo, number, strict=True)
    if approved != (head, checkout) or pr["base"]["sha"] != checkout:
        raise NotEligible("Head moved, or controller checkout is not current main")
    return approved


def event_target(event):
    """For an owner wake, scope this run to the commented PR (not the whole queue)."""
    if event in ("schedule", "workflow_dispatch"):
        return None
    if event != "issue_comment":
        raise RuntimeError("Unsupported publication event")
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as source:
        payload = json.load(source)
    comment, issue = payload["comment"], payload["issue"]
    number = issue.get("number")
    if (payload["action"] != "created" or comment["user"]["id"] != OWNER
            or comment["user"]["type"] != "User" or comment["body"] != "/check-briefing-publication"
            or not issue.get("pull_request") or type(number) is not int or number < 1):
        raise RuntimeError("Invalid owner publication wake")
    return number


def process_queue(repo, execute):
    if repo != REPO or os.environ.get("GITHUB_REF") != "refs/heads/main":
        raise RuntimeError("Queue is only supported on trusted main in the production repository")
    target = event_target(os.environ.get("GITHUB_EVENT_NAME"))
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if checkout != os.environ.get("GITHUB_SHA") or not SHA.fullmatch(checkout):
        raise RuntimeError("Checkout must match the trusted workflow commit")
    root = f"repos/{repo}"
    # Audit production settings even when the queue is empty.
    verify_native(gh("api", root), gh("api", f"{root}/rulesets/{RULESET}"),
                  list_pages(f"{root}/rules/branches/main?per_page=100"))
    candidates = []
    for pr in list_pages(f"{root}/pulls?state=open&base=main&per_page=100"):
        if target is not None and pr["number"] != target:
            continue
        try:
            day = identity(pr)
        except NotEligible:
            continue
        candidates.append((day, pr["number"], pr["head"]["sha"]))
    # One merge per run. An older blocked date must not starve today's briefing.
    for day, number, expected in sorted(candidates):
        def read(r, n):
            return trusted_snapshot(r, n, checkout)
        try:
            if not execute:
                authorize(repo, number, expected, read=read)
                print(json.dumps({"pr": number, "date": day, "head": expected, "mode": "observe"}))
                continue
            result = controlled_merge(repo, number, expected, read=read)
        except (NotEligible, RuntimeError) as error:
            # A policy denial may leave other dates actionable. A write failure,
            # unexpected response or API error stops the whole run.
            if isinstance(error, NotEligible) or str(error).startswith("Gate: "):
                print(json.dumps({"pr": number, "date": day, "blocked": str(error)}))
                continue
            raise
        commit = result.get("sha", "")
        if not SHA.fullmatch(commit):
            raise RuntimeError("GitHub did not return a valid resulting merge SHA")
        print(json.dumps({"pr": number, "date": day, "head": expected, "merge": commit}))
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            out.write(f"merge_sha={commit}\ndate={day}\npr={number}\n")
        return
    print("No eligible briefing merged")
