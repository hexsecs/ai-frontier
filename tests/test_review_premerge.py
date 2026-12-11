import unittest
from scripts.premerge_authorize import authorize

class AuthorizationTests(unittest.TestCase):
    def test_stable(self):
        h="a"*40
        self.assertEqual(authorize("o/r",1,h,lambda *_:(h,"base")),(h,"base"))
    def test_changed(self):
        h="a"*40
        values=iter([(h,"base"),(h,"newbase")])
        with self.assertRaises(RuntimeError):
            authorize("o/r",1,h,lambda *_:next(values))
    def test_outage(self):
        def unavailable(*_):
            raise OSError("API unavailable")
        with self.assertRaises(OSError):
            authorize("o/r",1,"a"*40,unavailable)
    def test_wrong_head(self):
        with self.assertRaises(RuntimeError):
            authorize("o/r",1,"a"*40,lambda *_:("b"*40,"base"))

class CheckCoverageTests(unittest.TestCase):
    def test_coverage(self):
        from scripts.premerge_authorize import verify_checks
        h="a"*40
        req=[("lint",1),("mining-audit",1)]
        runs=[dict(name=n,app={"id":1},head_sha=h,id=i,status="completed",conclusion="success") for i,(n,_) in enumerate(req)]
        verify_checks(req,runs,h)
        for bad in [runs[:1], [runs[0],dict(runs[1],conclusion="cancelled")], [runs[0],dict(runs[1],app={"id":2})], [runs[0],dict(runs[1],head_sha="b"*40)]]:
            with self.assertRaises(RuntimeError):
                verify_checks(req,bad,h)
    def test_skipped_draft_run_needs_a_fresh_ready_run(self):
        from scripts.premerge_authorize import verify_checks
        h="a"*40
        req=[("lint",1),("mining-audit",1)]
        skipped=[dict(name=n,app={"id":1},head_sha=h,id=i,status="completed",conclusion="skipped") for i,(n,_) in enumerate(req)]
        with self.assertRaises(RuntimeError):
            verify_checks(req,skipped,h)
        ready=[dict(r,id=r["id"]+10,conclusion="success") for r in skipped]
        verify_checks(req,skipped+ready,h)

class RulesetTests(unittest.TestCase):
    def test_ruleset_only(self):
        from scripts.premerge_authorize import required_contexts
        rule={"type":"required_status_checks","parameters":{"strict_required_status_checks_policy":True,"required_status_checks":[{"context":"lint","integration_id":15368}]}}
        self.assertEqual(required_contexts([rule]),[("lint",15368)])
        with self.assertRaises(RuntimeError):
            required_contexts([])
        rule["parameters"]["strict_required_status_checks_policy"]=False
        with self.assertRaises(RuntimeError):
            required_contexts([rule])

    def test_snapshot_requires_checks_from_every_rules_page(self):
        from unittest.mock import patch
        from scripts.premerge_authorize import snapshot
        h = "a"*40
        base = "b"*40
        def rule(*names):
            return {"type":"required_status_checks","parameters":{
                "strict_required_status_checks_policy":True,
                "required_status_checks":[{"context":n,"integration_id":1} for n in names]}}
        def run(n,i):
            return dict(name=n,app={"id":1},head_sha=h,id=i,status="completed",conclusion="success")
        def api(*args):
            if args[0] == "pr":
                return dict(headRefOid=h,baseRefOid=base,baseRefName="main",
                            mergeStateStatus="CLEAN",state="OPEN",isDraft=False)
            if "git/ref/heads/main" in args[-1]:
                return {"object":{"sha":base}}
            if args[1] == "graphql":
                return [{"data":{"repository":{"pullRequest":{
                    n:{"nodes":[]} for n in ("reviews","reviewThreads","comments")}}}}]
            if args[-1].endswith("/branches/main"):
                return {"protection":{"enabled":False}}
            if "/rules/branches/main" in args[-1]:
                self.assertIn("--paginate",args)
                self.assertIn("--slurp",args)
                return [[rule("lint","mining-audit")],[rule("extra")]]
            if "/check-runs?" in args[-1]:
                return [{"check_runs":[run("lint",1),run("mining-audit",2)]}]
            raise AssertionError(args)
        with patch("scripts.premerge_authorize.gh",side_effect=api), patch("scripts.premerge_authorize.check",return_value=None):
            with self.assertRaisesRegex(RuntimeError,"Missing required check: extra"):
                snapshot("o/r",1)


class ControlledMergeTests(unittest.TestCase):
    def test_merge_requires_fresh_authorization(self):
        from unittest.mock import Mock
        from scripts.premerge_authorize import controlled_merge
        h = "a"*40
        request = Mock(return_value={"merged":True})
        read = Mock(side_effect=[(h,"base"),OSError("API unavailable")])
        with self.assertRaises(OSError):
            controlled_merge("o/r",1,h,read=read,request=request)
        request.assert_not_called()
        read = Mock(side_effect=[(h,"base"),("b"*40,"base")])
        with self.assertRaises(RuntimeError):
            controlled_merge("o/r",1,h,read=read,request=request)
        request.assert_not_called()
        read = Mock(return_value=(h,"base"))
        controlled_merge("o/r",1,h,read=read,request=request)
        self.assertEqual(read.call_count,2)
        request.assert_called_once_with("api","--method","PUT","repos/o/r/pulls/1/merge",
                                        "-f","sha="+h,"-f","merge_method=squash")
    def test_merge_rejection(self):
        from scripts.premerge_authorize import controlled_merge
        h = "a"*40
        with self.assertRaises(RuntimeError):
            controlled_merge("o/r",1,h,read=lambda *_:(h,"base"),
                             request=lambda *_:{"merged":False})


class BriefingEligibilityTests(unittest.TestCase):
    def test_owner_scope_and_branch(self):
        from copy import deepcopy
        from scripts.briefing_publication import identity, REPO, OWNER, NotEligible
        pr = {"user": {"id": OWNER, "type": "User"}, "auto_merge": None, "draft": False,
              "state": "open", "base": {"ref": "main", "repo": {"full_name": REPO}},
              "head": {"ref": "ingest/briefing-2026-12-05", "repo": {"full_name": REPO}}}
        self.assertEqual(identity(pr), "2026-12-05")
        for key, field, value in (
            ("user", "id", OWNER + 1), ("user", "type", "Bot"),
            ("head", "repo", {"full_name": "fork/ai-frontier"}),
            ("base", "ref", "dev"), ("head", "ref", "ingest/briefing-2026-02-31"),
            ("head", "ref", "fix/briefing-2026-12-05"),
            (None, "draft", True), (None, "state", "closed"),
            (None, "auto_merge", {"enabled": True}),
        ):
            with self.subTest(field=field, value=value):
                candidate = deepcopy(pr)
                (candidate[key] if key else candidate)[field] = value
                with self.assertRaises(NotEligible):
                    identity(candidate)

    def test_native_gate_fail_closed(self):
        from copy import deepcopy
        from scripts.briefing_publication import verify_native, REPO, RULESET, NotEligible
        repo = {"full_name": REPO, "default_branch": "main", "allow_auto_merge": False,
                "allow_squash_merge": True}
        details = {"id": RULESET, "enforcement": "active", "bypass_actors": [],
                   "updated_at": "2026-12-03T03:22:26.440-05:00"}
        guards = {"type": "pull_request", "ruleset_id": RULESET, "parameters": {
            "dismiss_stale_reviews_on_push": True, "required_review_thread_resolution": True,
            "allowed_merge_methods": ["squash"]}}
        checks = {"type": "required_status_checks", "ruleset_id": RULESET, "parameters": {
            "strict_required_status_checks_policy": True,
            "required_status_checks": [
                {"context": name, "integration_id": 15368} for name in ("lint", "mining-audit")]}}
        verify_native(repo, details, [guards, checks])
        hidden = {k:v for k,v in details.items() if k != "bypass_actors"}
        verify_native(repo, hidden, [guards, checks])
        blocked = deepcopy(checks)
        blocked["parameters"]["required_status_checks"][1]["integration_id"] = 1
        for override in [([guards, blocked], repo, details),
                         ([guards, checks], dict(repo, allow_auto_merge=True), details),
                         ([guards, checks], repo, dict(details, bypass_actors=[{"actor_id": 3}])),
                         ([guards, checks], repo, dict(hidden, updated_at="2026-12-04T00:00:00Z")),
                         ([guards, checks], repo, dict(hidden, updated_at=None)),
                         ([guards, checks], repo, dict(hidden, current_user_can_bypass="always")),
                         ([checks], repo, details), ([guards], repo, details)]:
            with self.subTest(override=override):
                with self.assertRaises(NotEligible):
                    rules, metadata, ruleset = override
                    verify_native(metadata, ruleset, rules)

    def test_event_wake_is_owner_only_and_scoped_to_one_pull_request(self):
        import json
        import os
        import tempfile
        from copy import deepcopy
        from unittest.mock import patch
        from scripts.briefing_publication import OWNER, event_target

        for event in ("schedule", "workflow_dispatch"):
            self.assertIsNone(event_target(event))
        with self.assertRaises(RuntimeError):
            event_target("pull_request_target")
        payload = {
            "action": "created",
            "issue": {"pull_request": {"url": "pointer"}, "number": 80},
            "comment": {"body": "/check-briefing-publication",
                        "user": {"id": OWNER, "type": "User"}},
        }
        with tempfile.TemporaryDirectory() as temp:
            path = os.path.join(temp, "event.json")
            def write(data):
                with open(path, "w", encoding="utf-8") as file:
                    json.dump(data, file)
            with patch.dict(os.environ, {"GITHUB_EVENT_PATH": path}):
                write(payload)
                self.assertEqual(event_target("issue_comment"), 80)
                for section, field, value in (
                    (None, "action", "edited"), ("issue", "number", "80"),
                    ("issue", "pull_request", None), ("comment", "body", "other"),
                    ("comment", "user", {"id": 0, "type": "User"}),
                    ("comment", "user", {"id": OWNER, "type": "Bot"}),
                ):
                    with self.subTest(field=field, value=value):
                        candidate = deepcopy(payload)
                        (candidate[section] if section else candidate)[field] = value
                        write(candidate)
                        with self.assertRaises(RuntimeError):
                            event_target("issue_comment")

    def test_file_scope_and_index_integrity(self):
        from copy import deepcopy
        from scripts.briefing_publication import verify_files, NotEligible
        day = "2026-12-05"
        article = f"wiki/briefings/2026/12/{day}.md"
        index = "wiki/briefings/index.md"
        canonical = "wiki/concepts/trusted-state.md"
        files = [{"filename": article, "status": "added"},
                 {"filename": index, "status": "modified",
                  "patch": f"+- [{day}](./2026/12/{day}.md) — new briefing."},
                 {"filename": canonical, "status": "modified"}]
        tree = {"truncated": False,
                "tree": [dict(path=f["filename"], mode="100644", type="blob") for f in files]}
        verify_files(day, files, 3, tree)
        bad_link = f"+- [{day}](https://example.com/{day}.md)"
        for idx, key, value in (
            (0, "status", "modified"), (1, "patch", bad_link),
            (1, "patch", files[1]["patch"] + "\n-- prior archive link"),
            (2, "filename", ".github/workflows/pages.yml"),
            (2, "filename", "wiki/briefings/2026/12/2026-12-04.md"),
            (2, "status", "removed"),
        ):
            copy = deepcopy(files)
            copy[idx][key] = value
            with self.subTest(idx=idx, key=key, value=value):
                with self.assertRaises(NotEligible):
                    verify_files(day, copy, 3, tree)
        sym = deepcopy(tree)
        sym["tree"][2]["mode"] = "120000"
        for bad_tree, count in [(sym, 3), (dict(tree, truncated=True), 3), (tree, 4)]:
            with self.assertRaises(NotEligible):
                verify_files(day, files, count, bad_tree)

    def test_deployed_payload_requires_article_and_link(self):
        from scripts.verify_briefing_deployment import verify
        article = {"id": "briefings/2026/12/2026-12-05", "html": "<h1>Hello</h1>"}
        index = {"id": "briefings/index", "html": f'<a href="#/page/{article["id"]}">today</a>'}
        self.assertTrue(verify({"pages": [index, article]}, "2026-12-05"))
        for pages in ([index], [article], [dict(index, html="date only"), article]):
            self.assertFalse(verify({"pages": pages}, "2026-12-05"))

    def test_submission_is_owner_and_bound_to_head_and_date(self):
        from scripts.briefing_publication import verify_submission, NotEligible, OWNER
        h = "a"*40
        day = "2026-12-05"
        marker = f"<!-- ai-frontier-briefing-ready:v1 date={day} head={h} -->"
        c = dict(user={"id": OWNER, "type": "User"}, created_at="same", updated_at="same",
                 body="@codex review\n" + marker)
        verify_submission(day, h, [c])
        for candidate in [dict(c, user=None), dict(c, updated_at="edited"),
                          dict(c, body="> " + marker),
                          dict(c, user={"id": OWNER + 1, "type": "User"}),
                          dict(c, body=marker.replace(h, "c"*40)),
                          dict(c, body=marker.replace(day, "2026-12-04"))]:
            with self.assertRaises(NotEligible):
                verify_submission(day, h, [candidate])

    def test_latest_codex_summary_is_required_for_controller(self):
        import json
        from scripts.check_review_gate import verify_latest_summary
        h = "a"*40
        code = {"commit_sha": h, "status": "completed", "has_unresolved_findings": False}
        author = {"login": "chatgpt-codex-connector[bot]", "__typename": "Bot"}

        def state(c, security=None, writer=author):
            return {"author": writer, "body": "<!-- codex-pull-request-review-summary -->\n"
                    "<!-- codex-review-state:v1 " + json.dumps(
                        {"code_review": c, "security_review": security}) + " -->"}

        self.assertIsNone(verify_latest_summary([state(code)], h))
        for comments in ([], [state(dict(code, status="running"))],
                         [state(dict(code, has_unresolved_findings=True))],
                         [state(dict(code, commit_sha="b"*40))],
                         [state(code, dict(code, status="running"))],
                         [state(code, writer={"login": "someone", "__typename": "User"})],
                         [state(code), state(code)]):
            with self.subTest(comments=comments):
                self.assertIsNotNone(verify_latest_summary(comments, h))
