import copy
import subprocess
import tempfile
import unittest
from pathlib import Path
from scripts.cleanup_briefing_branches import REPO, cleanup, eligible

HEAD, MERGED, MAIN = "a" * 40, "b" * 40, "c" * 40
NAME = "ingest/briefing-2027-01-01"
BRANCH = {"name": NAME, "protected": False, "commit": {"sha": HEAD}}
PR = {"number": 120, "state": "closed", "merged_at": "2027-01-01T14:13:16Z",
      "merge_commit_sha": MERGED,
      "head": {"ref": NAME, "sha": HEAD, "repo": {"full_name": REPO}},
      "base": {"ref": "main", "repo": {"full_name": REPO}}}


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.branch = copy.deepcopy(BRANCH)
        self.pr = copy.deepcopy(PR)
        self.open = []
        self.pushes = []
        self.fresh_branch = self.branch
        self.fresh_pr = self.pr
        self.fresh_open = self.open
        self.fresh_main = MAIN
        self.tree_match = True
        self.ancestor = True
        self.open_reads = 0
        self.main_reads = 0

    def git(self, *args):
        if args[0] == "merge-base":
            if not self.ancestor:
                raise subprocess.CalledProcessError(1, args)
        elif args[0] == "rev-parse":
            return "same" if self.tree_match or args[1].startswith(HEAD) else "different"
        elif args[0] == "push":
            self.pushes.append(args)
        else:
            self.fail(f"Unexpected command: {args}")

    def api(self, path, *, paginate=False):
        relative = path.removeprefix(f"repos/{REPO}")
        if relative == "":
            return {"default_branch": "main"}
        if relative == "/git/ref/heads/main":
            self.main_reads += 1
            return {"object": {"sha": MAIN if self.main_reads == 1 else self.fresh_main}}
        if relative.startswith("/branches?"):
            return [self.branch]
        if relative.startswith("/branches/"):
            return self.fresh_branch
        if relative.startswith("/pulls?state=open"):
            self.open_reads += 1
            return self.open if self.open_reads == 1 else self.fresh_open
        if relative.startswith("/pulls?state=closed"):
            return [self.pr]
        if relative == "/pulls/120":
            return self.fresh_pr
        self.fail(f"Unexpected path: {path}")

    def run_cleanup(self, execute=True):
        cleanup(execute=execute, request=self.api, run_git=self.git)

    def test_exact_squash_is_eligible(self):
        self.run_cleanup()
        ref = "refs/heads/" + NAME
        self.assertEqual(self.pushes, [("push", "--porcelain", f"--force-with-lease={ref}:{HEAD}", "origin", ":" + ref)])

    def test_dry_run(self):
        self.run_cleanup(False)
        self.assertEqual(self.pushes, [])

    def test_protected_or_nonbriefing(self):
        for name, protected in [("main", False), ("feature/work", False), (NAME, True)]:
            with self.subTest(name=name, protected=protected):
                self.branch.update(name=name, protected=protected)
                self.run_cleanup()
                self.assertEqual(self.pushes, [])

    def test_nonmatching_head(self):
        self.branch["commit"]["sha"] = "d" * 40
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_closed_unmerged(self):
        self.pr["merged_at"] = None
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_fork_same_branch_name(self):
        self.pr["head"]["repo"]["full_name"] = "someone/fork"
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_tree_mismatch(self):
        self.tree_match = False
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_merge_not_in_main(self):
        self.ancestor = False
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_open_pr_head_and_base(self):
        for side in ("head", "base"):
            with self.subTest(side=side):
                self.open_reads = 0
                p = copy.deepcopy(PR)
                p[side] = {"ref": NAME, "repo": {"full_name": REPO}}
                self.open = [p]
                self.run_cleanup()
                self.assertEqual(self.pushes, [])

    def test_open_pr_created_during_scan(self):
        self.fresh_open = [PR]
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_branch_moves_during_scan(self):
        self.fresh_branch = copy.deepcopy(self.branch)
        self.fresh_branch["commit"]["sha"] = "d" * 40
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_main_moves_during_scan(self):
        self.fresh_main = "d" * 40
        self.run_cleanup()
        self.assertEqual(self.pushes, [])

    def test_api_error_fails_closed(self):
        def bad(path, **kwargs):
            if path.startswith(f"repos/{REPO}/pulls"):
                raise RuntimeError("API unavailable")
            return self.api(path, **kwargs)
        with self.assertRaises(RuntimeError):
            cleanup(execute=True, request=bad, run_git=self.git)
        self.assertEqual(self.pushes, [])

    def test_git_lease_rejects_branch_update(self):
        # Exercise real Git, not just the mocked command.
        with tempfile.TemporaryDirectory() as tmp:
            remote, local = Path(tmp) / "remote.git", Path(tmp) / "local"
            def g(*args, cwd=tmp, check=True):
                return subprocess.run(["git", *args], cwd=cwd, check=check,
                                      text=True, capture_output=True)
            g("init", "--bare", str(remote))
            g("init", "-b", "main", str(local))
            g("config", "user.email", "test@example.invalid", cwd=local)
            g("config", "user.name", "Test", cwd=local)
            g("commit", "--allow-empty", "-m", "first", cwd=local)
            old = g("rev-parse", "HEAD", cwd=local).stdout.strip()
            ref = "refs/heads/" + NAME
            g("remote", "add", "origin", str(remote), cwd=local)
            g("push", "origin", "HEAD:" + ref, cwd=local)
            g("commit", "--allow-empty", "-m", "new work", cwd=local)
            new = g("rev-parse", "HEAD", cwd=local).stdout.strip()
            g("push", "origin", "HEAD:" + ref, cwd=local)
            result = g("push", "--force-with-lease=" + ref + ":" + old, "origin",
                       ":" + ref, cwd=local, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(g("rev-parse", ref, cwd=remote).stdout.strip(), new)
            g("push", "--force-with-lease=" + ref + ":" + new, "origin", ":" + ref, cwd=local)
            self.assertNotEqual(g("rev-parse", "--verify", ref, cwd=remote, check=False).returncode, 0)


if __name__ == "__main__":
    unittest.main()
