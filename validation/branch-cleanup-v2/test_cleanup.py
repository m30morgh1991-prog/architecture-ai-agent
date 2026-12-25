"""SIMULATED tests: local fake GitHub server only. No GitHub token or real DELETE."""
import json, os, socket, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit
import cleanup_branches as cb

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, "manifest.json")
with open(MANIFEST, encoding="utf-8") as fh:
    M = json.load(fh)
C = M["candidates"]
FIRST, SHA1, SECOND = C[0]["branch"], C[0]["expected_sha"], C[1]["branch"]
BACKUP = "backup/2026-11-23-c58b2f0"


class Fake:
    def __init__(self):
        self.b = {c["branch"]: {"sha": c["expected_sha"], "protected": False} for c in C}
        self.b["main"] = {"sha": M["main_sha_at_verification"], "protected": True}
        self.b[BACKUP] = {"sha": "c58b2f0", "protected": False}
        self.pulls, self.rules, self.ahead, self.log = [], {}, {}, []
        self.hook = lambda method, path, n: None
        fake = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def reply(s, code, obj=None):
                body = b"" if obj is None else json.dumps(obj).encode()
                s.send_response(code)
                s.send_header("Content-Length", str(len(body)))
                s.end_headers()
                s.wfile.write(body)
            def handle_any(s):
                path = unquote(urlsplit(s.path).path.split(cb.REPO, 1)[1])
                page = 2 if "&page=2" in s.path else 1
                fake.log.append((s.command, path))
                fault = fake.hook(s.command, path, fake.log.count((s.command, path)))
                if fault == "drop":
                    s.close_connection = True
                    return
                if fault:
                    return s.reply(fault, {"message": "simulated"})
                if s.command == "DELETE":
                    fake.b.pop(path[len("/git/refs/heads/"):])
                    return s.reply(204)
                if path.startswith("/branches/"):
                    n = path[10:]
                    x = fake.b.get(n)
                    return s.reply(200, {"name": n, "commit": {"sha": x["sha"]},
                                         "protected": x["protected"]}) if x else s.reply(404, {})
                if path == "/pulls":
                    return s.reply(200, fake.pulls if page == 1 else [])
                if path.startswith("/rules/branches/"):
                    return s.reply(200, fake.rules.get(path[16:], []) if page == 1 else [])
                if path.startswith("/compare/"):
                    return s.reply(200, {"ahead_by": fake.ahead.get(path.split("...")[1], 0)})
                s.reply(404, {})
            do_GET = do_DELETE = handle_any

        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.srv.daemon_threads = True
        self.url = "http://127.0.0.1:%d" % self.srv.server_port
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()

    def deletes(self):
        return [p for m, p in self.log if m == "DELETE"]


def pr(n, head="x", base="main"):
    return {"number": n, "head": {"ref": head}, "base": {"ref": base}}


class T(unittest.TestCase):
    def setUp(self):
        self.f = Fake()
        self.d = tempfile.TemporaryDirectory()
        self.out = os.path.join(self.d.name, "r.json")
        self.original_sleep = cb.time.sleep
        cb.time.sleep = lambda *_: None

    def tearDown(self):
        cb.time.sleep = self.original_sleep
        self.f.srv.shutdown()
        self.f.srv.server_close()
        self.f.thread.join(timeout=2)
        self.d.cleanup()

    def go(self, execute=False, api=None):
        r = cb.run(MANIFEST, self.out, execute, cb.REPO if execute else "",
                   "SECRET-TOKEN", api or self.f.url, log=lambda *_: None)
        with open(self.out, encoding="utf-8") as fh:
            saved = fh.read()
        self.assertEqual(json.loads(saved), r)
        self.assertNotIn("SECRET-TOKEN", saved)
        return r

    def on_check(self, k, change):
        def hook(m, p, n):
            if m == "GET" and p == "/branches/" + FIRST and n == k:
                change()
        self.f.hook = hook

    def rejected_first(self, r, text):
        x = [e for e in r["rejected"] if e["branch"] == FIRST]
        self.assertEqual(len(x), 1, r["rejected"])
        self.assertIn(text, x[0]["reason"])
        self.assertNotIn("/git/refs/heads/" + FIRST, self.f.deletes())
        self.assertIn(FIRST, self.f.b)

    def test_dry_run_get_only_and_lists_all(self):
        r = self.go()
        self.assertEqual((r["run_status"], len(r["eligible"])), ("COMPLETED", 44))
        self.assertEqual({m for m, _ in self.f.log}, {"GET"})

    def test_execute_on_fake_deletes_only_allowlist(self):
        r = self.go(True)
        self.assertEqual(len(r["deleted"]), 44)
        self.assertEqual(set(self.f.b), {"main", BACKUP})

    def test_sha_changed_before_run(self):
        self.f.b[FIRST]["sha"] = "0" * 40
        self.rejected_first(self.go(), "SHA changed")

    def test_sha_changed_between_check_and_delete(self):
        self.on_check(2, lambda: self.f.b[FIRST].update(sha="0" * 40))
        self.rejected_first(self.go(True), "pre-delete re-check: SHA changed")

    def test_branch_disappears_before_delete(self):
        self.on_check(2, lambda: self.f.b.pop(FIRST))
        r = self.go(True)
        self.assertIn("does not exist", r["rejected"][0]["reason"])
        self.assertNotIn("/git/refs/heads/" + FIRST, self.f.deletes())

    def test_new_pr_head_before_delete(self):
        self.on_check(2, lambda: self.f.pulls.append(pr(900, head=FIRST)))
        self.rejected_first(self.go(True), "head of open PR(s) #900")

    def test_new_pr_base_before_delete(self):
        self.on_check(2, lambda: self.f.pulls.append(pr(901, base=FIRST)))
        self.rejected_first(self.go(True), "base of open PR(s) #901")

    def test_protection_added_before_delete(self):
        self.on_check(2, lambda: self.f.b[FIRST].update(protected=True))
        self.rejected_first(self.go(True), "protected")

    def test_ruleset_added_before_delete(self):
        self.on_check(2, lambda: self.f.rules.update({FIRST: [{"type": "deletion"}]}))
        self.rejected_first(self.go(True), "ruleset")

    def test_ahead_of_main(self):
        self.f.ahead[SHA1] = 3
        self.rejected_first(self.go(True), "ahead_by=3")

    def fail_on(self, path, code, method="GET"):
        self.f.hook = lambda m, p, n: code if (m, p) == (method, path) else None

    def test_500_dry_run_records_and_continues(self):
        self.fail_on("/branches/" + FIRST, 500)
        r = self.go()
        self.assertEqual((r["run_status"], len(r["errors"]), len(r["eligible"])),
                         ("COMPLETED_WITH_ERRORS", 1, 43))

    def test_500_execute_stops(self):
        self.fail_on("/branches/" + SECOND, 500)
        r = self.go(True)
        self.assertEqual((r["run_status"], len(r["deleted"]), len(r["not_evaluated"])),
                         ("BLOCKED", 1, 42))

    def test_403_and_429_stop_immediately(self):
        for code in (403, 429):
            self.fail_on("/pulls", code)
            r = self.go(True)
            self.assertEqual((r["run_status"], len(r["not_evaluated"]), self.f.deletes()),
                             ("BLOCKED", 44, []))

    def test_ruleset_endpoint_error_is_not_eligible(self):
        self.fail_on("/rules/branches/" + FIRST, 404)
        r = self.go()
        self.assertEqual(r["errors"][0]["branch"], FIRST)
        self.assertNotIn(FIRST, [e["branch"] for e in r["eligible"]])

    def test_delete_refused_422(self):
        self.fail_on("/git/refs/heads/" + FIRST, 422, "DELETE")
        r = self.go(True)
        self.assertEqual((r["run_status"], r["deleted"], r["errors"][0]["delete_outcome"]),
                         ("BLOCKED", [], "not_deleted"))
        self.assertEqual(len(self.f.deletes()), 1)

    def test_server_unreachable(self):
        s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
        r = self.go(True, api="http://127.0.0.1:%d" % port)
        self.assertEqual((r["run_status"], len(r["not_evaluated"])), ("BLOCKED", 44))

    def test_drop_mid_run_keeps_partial_report(self):
        self.f.hook = lambda m, p, n: "drop" if p == "/branches/" + SECOND else None
        r = self.go(True)
        self.assertEqual((r["run_status"], len(r["deleted"]), len(r["not_evaluated"])),
                         ("BLOCKED", 1, 42))
        self.assertEqual(len(self.f.deletes()), 1)

    def test_delete_reply_lost_branch_remains(self):
        self.f.hook = lambda m, p, n: "drop" if m == "DELETE" else None
        r = self.go(True)
        self.assertEqual(r["errors"][0]["delete_outcome"], "not_deleted")
        self.assertEqual(len(self.f.deletes()), 1)

    def test_delete_reply_lost_branch_gone_is_unknown(self):
        def hook(m, p, n):
            if m == "DELETE":
                self.f.b.pop(FIRST); return "drop"
        self.f.hook = hook
        r = self.go(True)
        self.assertEqual((r["errors"][0]["delete_outcome"], r["deleted"]), ("unknown", []))

    def test_missing_backup_blocks_execute(self):
        del self.f.b[BACKUP]
        r = self.go(True)
        self.assertEqual((r["run_status"], self.f.deletes()), ("BLOCKED", []))

    def test_backup_disappears_before_later_delete_stops(self):
        def hook(m, p, n):
            if m == "GET" and p == "/branches/" + BACKUP and n == 3:
                self.f.b.pop(BACKUP, None)
        self.f.hook = hook
        r = self.go(True)
        self.assertEqual(r["run_status"], "BLOCKED")
        self.assertEqual(len(r["deleted"]), 1)
        self.assertIn(FIRST, r["deleted"][0]["branch"])
        self.assertIn(SECOND, self.f.b)

    def test_live_execute_is_disabled(self):
        with self.assertRaises(SystemExit):
            cb.run(MANIFEST, self.out, execute=True, confirm_repo=cb.REPO,
                   token="dummy", api=cb.API, log=lambda *_: None)
        self.assertEqual(self.f.log, [])

    def test_last_moment_pr_race_is_demonstrated_and_documented(self):
        def hook(m, p, n):
            if m == "DELETE" and p == "/git/refs/heads/" + FIRST:
                self.f.pulls.append(pr(999, head=FIRST))
        self.f.hook = hook
        r = self.go(True)
        self.assertIn("/git/refs/heads/" + FIRST, self.f.deletes())
        self.assertIn(FIRST, [x["branch"] for x in r["deleted"]])

    def test_bad_confirm_and_no_token(self):
        for kw in ({"execute": True, "confirm_repo": "wrong", "token": "t"}, {"token": ""}):
            with self.assertRaises(SystemExit):
                cb.run(MANIFEST, self.out, api=self.f.url, **kw)
        self.assertEqual(self.f.log, [])

    def test_manifest_with_main_is_refused(self):
        bad = json.loads(json.dumps(M)); bad["candidates"][0]["branch"] = "main"
        p = os.path.join(self.d.name, "m.json")
        with open(p, "w") as fh:
            json.dump(bad, fh)
        with self.assertRaises(ValueError):
            cb.run(p, self.out, token="t", api=self.f.url)


if __name__ == "__main__":
    unittest.main()
