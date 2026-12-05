"""Fail closed on missing, stale or unresolved Codex review evidence."""
import re
import sys
import json
import os
import subprocess

TRUSTED = "chatgpt-codex-connector"

def trusted(author):
    author = author or {}
    return author.get("__typename") == "Bot" and author.get("login", "").removesuffix("[bot]") == TRUSTED

def check(pr, reviews, threads, main_sha, comments=(), resolve=None):
    head = pr["headRefOid"]
    if pr["baseRefOid"] != main_sha or pr["mergeStateStatus"] in ("BEHIND", "DIRTY", "UNKNOWN"):
        return "Synchronize with current main before review"
    receipts = []
    for review in reviews:
        if not trusted(review.get("author")):
            continue
        if review.get("state") not in ("COMMENTED", "APPROVED"):
            continue
        if review.get("commit", {}).get("oid") != head:
            continue
        if "<!-- codex-review-receipt:v1 -->" not in review.get("body", ""):
            continue
        receipts.append(review)
    for comment in comments:
        if not trusted(comment.get("author")):
            continue
        body = comment.get("body", "")
        if "<!-- codex-review-receipt:v1 -->" not in body:
            continue
        matches = re.findall(r"(?m)^\s*\*\*Reviewed commit:\*\*\s*`([0-9a-f]{10,40})`\s*$", body)
        if len(matches) == 1:
            ref = matches[0]
            resolved = ref if len(ref) == 40 else (resolve(ref) if resolve else None)
            if resolved == head and head.startswith(ref):
                receipts.append(comment)
    if not receipts:
        return "No trusted review receipt for current head"
    for thread in threads:
        if not thread["isResolved"]:
            return "Unresolved review thread"
    if any(r.get("state") == "CHANGES_REQUESTED" for r in reviews):
        return "Changes requested; dismiss superseded review or obtain resolution"
    return None

def verify_latest_summary(comments, head):
    """A same-head receipt cannot override a later incomplete review."""
    states = []
    for comment in comments:
        if not trusted(comment.get("author")):
            continue
        body = comment.get("body") or ""
        if not body.startswith("<!-- codex-pull-request-review-summary -->"):
            continue
        match = re.search(r"(?m)^<!-- codex-review-state:v1 (.+) -->$", body)
        if not match:
            return "Trusted Codex review summary has unknown format"
        try:
            states.append(json.loads(match[1]))
        except ValueError:
            return "Trusted Codex review summary is invalid"
    if len(states) != 1 or not isinstance(states[0], dict):
        return "No unique current Codex review summary"
    state = states[0]
    code = state.get("code_review") or {}
    if (not isinstance(code, dict) or code.get("commit_sha") != head
            or code.get("status") != "completed"
            or code.get("has_unresolved_findings") is not False):
        return "Current-head Codex code review incomplete or has findings"
    security = state.get("security_review") or {}
    if not isinstance(security, dict):
        return "Invalid Codex security review state"
    if security.get("commit_sha") == head and (
            security.get("status") != "completed"
            or security.get("has_unresolved_findings") is not False):
        return "Current-head Codex security review incomplete or has findings"
    return None

def resolve_commit(ref):
    if not re.fullmatch(r"[0-9a-f]{10,39}", ref):
        return None
    repo = os.environ["GITHUB_REPOSITORY"]
    # GitHub commit lookup must succeed and return a full matching SHA.
    # Ambiguous or unavailable lookups are not evidence.
    result = subprocess.run(["gh", "api", f"repos/{repo}/commits/{ref}", "--jq", ".sha"], capture_output=True, text=True)
    sha = result.stdout.strip()
    if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", sha) and sha.startswith(ref):
        return sha
    return None

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        data = json.load(f)
    error = check(data["pr"], data["reviews"], data["threads"], data["main_sha"], data["comments"], resolve_commit)
    if error:
        sys.exit(error)
    print("Current-head review gate passed")
