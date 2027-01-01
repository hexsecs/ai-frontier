"""Retire only exact, fully integrated daily briefing heads; audit by default."""
import argparse
import json
import re
import subprocess
from urllib.parse import quote

REPO = "hexsecs/ai-frontier"
BRIEFING = re.compile(r"ingest/briefing-[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")


def api(path, *, paginate=False):
    args = ["gh", "api"]
    if paginate:
        args += ["--paginate", "--slurp"]
    data = json.loads(subprocess.check_output([*args, path], text=True))
    if not paginate:
        return data
    if not isinstance(data, list) or not data or any(not isinstance(p, list) for p in data):
        raise RuntimeError("Incomplete or invalid paginated API response")
    return [item for page in data for item in page]


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def sha(value):
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise RuntimeError("Invalid Git object ID")
    return value


def same_repo(side):
    return (side.get("repo") or {}).get("full_name") == REPO


def referenced(branch, open_prs):
    return any(
        same_repo(p[side]) and p[side]["ref"] == branch
        for p in open_prs for side in ("head", "base")
    )


def eligible(branch, pr, open_prs, main, run_git=git):
    name = branch["name"]
    if not BRIEFING.fullmatch(name) or branch["protected"] is not False:
        return False
    if referenced(name, open_prs):
        return False
    head = sha(branch["commit"]["sha"])
    if not (
        pr["state"] == "closed" and pr["merged_at"] and
        same_repo(pr["head"]) and same_repo(pr["base"]) and
        pr["head"]["ref"] == name and pr["head"]["sha"] == head and
        pr["base"]["ref"] == "main" and pr["merge_commit_sha"]
    ):
        return False
    merged = sha(pr["merge_commit_sha"])
    # A squash merge changes commit IDs; require the entire final tree to
    # equal the historical merge tree, not merely a merged PR label.
    try:
        run_git("merge-base", "--is-ancestor", merged, sha(main))
    except subprocess.CalledProcessError as exc:
        if exc.returncode == 1:
            return False
        raise
    return run_git("rev-parse", head + "^{tree}") == run_git("rev-parse", merged + "^{tree}")


def cleanup(*, execute=False, request=api, run_git=git):
    root = f"repos/{REPO}"
    if request(root)["default_branch"] != "main":
        raise RuntimeError("Unexpected default branch")
    main = sha(request(root + "/git/ref/heads/main")["object"]["sha"])
    branches = request(root + "/branches?per_page=100", paginate=True)
    open_path = root + "/pulls?state=open&per_page=100"
    open_prs = request(open_path, paginate=True)
    for branch in branches:
        name = branch["name"]
        if not BRIEFING.fullmatch(name) or branch["protected"] is not False:
            continue
        if referenced(name, open_prs):
            continue
        head = sha(branch["commit"]["sha"])
        query = quote("hexsecs:" + name, safe="")
        closed = request(
            root + f"/pulls?state=closed&base=main&head={query}&per_page=100",
            paginate=True,
        )
        matches = [p for p in closed if eligible(branch, p, open_prs, main, run_git)]
        if len(matches) != 1:
            print(json.dumps({"branch": name, "head": head, "result": "retained; no unique exact merge proof"}))
            continue
        pr = matches[0]
        evidence = {"branch": name, "head": head, "pr": pr["number"], "merge": pr["merge_commit_sha"]}
        if not execute:
            print(json.dumps({**evidence, "result": "eligible (dry run)"}))
            continue
        # Re-read live state immediately before the compare-and-delete push.
        # No deletion if the branch, PR, main or open references changed.
        fresh = request(root + "/branches/" + quote(name, safe=""))
        fresh_pr = request(root + f"/pulls/{pr['number']}")
        fresh_open = request(open_path, paginate=True)
        fresh_main = sha(request(root + "/git/ref/heads/main")["object"]["sha"])
        if (fresh_main != main or fresh["name"] != name or
                fresh["commit"]["sha"] != head or
                fresh_pr["merge_commit_sha"] != pr["merge_commit_sha"] or
                not eligible(fresh, fresh_pr, fresh_open, fresh_main, run_git)):
            print(json.dumps({**evidence, "result": "retained; state changed"}))
            continue
        ref = "refs/heads/" + name
        run_git("push", "--porcelain", "--force-with-lease=" + ref + ":" + head,
                "origin", ":" + ref)
        print(json.dumps({**evidence, "result": "deleted"}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    cleanup(execute=args.execute)


if __name__ == "__main__":
    main()
