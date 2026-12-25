#!/usr/bin/env python3
"""Conservative GitHub branch cleanup helper (v2 sandbox copy).
Default: DRY RUN (GET requests only). Live GitHub deletion is deliberately disabled.
Python 3.9+, standard library only.
"""
import argparse, http.client, json, os, sys, time
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import quote

API = "https://api.github.com"
REPO = "m30morgh1991-prog/architecture-ai-agent"
NEVER_DELETE = ("main", "backup/2026-11-23-c58b2f0")


class ApiError(Exception):
    def __init__(self, message, status=None, fatal=False):
        super().__init__(message)
        self.status, self.fatal = status, fatal


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class GitHub:
    def __init__(self, api, repo, token):
        self.base, self.token = api + "/repos/" + repo, token

    def call(self, path, method="GET"):
        req = Request(self.base + path, method=method)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        req.add_header("Authorization", "Bearer " + self.token)
        req.add_header("Cache-Control", "no-cache")
        try:
            with urlopen(req, timeout=30) as resp:
                body = resp.read()
                return resp.status, json.loads(body.decode("utf-8")) if body else None
        except HTTPError as e:
            try:
                msg = str(json.loads(e.read().decode("utf-8", "replace")).get("message", ""))[:200]
            except Exception:
                msg = ""
            fatal = e.code in (401, 403, 429)
            raise ApiError("HTTP %s on %s %s %s" % (e.code, method, path, msg), e.code, fatal)
        except (OSError, http.client.HTTPException) as e:
            raise ApiError("connection failure on %s %s: %s" % (method, path, type(e).__name__), None, True)
        except ValueError:
            raise ApiError("invalid JSON from %s %s" % (method, path), None, True)

    def get(self, path):
        status, data = self.call(path)
        if status != 200:
            raise ApiError("unexpected HTTP %s on GET %s" % (status, path), status, True)
        return data

    def paged(self, path):
        page, items = 1, []
        while True:
            data = self.get("%s%sper_page=100&page=%d" % (path, "&" if "?" in path else "?", page))
            if not isinstance(data, list):
                raise ApiError("unexpected response shape for " + path, None, True)
            items.extend(data)
            if len(data) < 100:
                return items
            page += 1

    def branch(self, name):
        try:
            return self.get("/branches/" + quote(name, safe="/"))
        except ApiError as e:
            if e.status == 404:
                return None
            raise

    def main_sha(self):
        b = self.branch("main")
        if b is None:
            raise ApiError("main branch not found", 404, True)
        return b["commit"]["sha"]


def check_branch(gh, name, expected):
    ev = {"checked_at": now()}
    if name in NEVER_DELETE:
        return "on the never-delete list", ev
    b = gh.branch(name)
    ev["exists"] = b is not None
    if b is None:
        return "branch does not exist", ev
    if b.get("name") != name:
        return "API returned a different branch (renamed?): %s" % b.get("name"), ev
    ev["observed_sha"] = b["commit"]["sha"]
    if ev["observed_sha"] != expected:
        return "SHA changed since audit", ev
    if b.get("protected") is not False:
        return "branch is protected (or protection flag missing)", ev
    ev["protected"] = False
    rules = gh.paged("/rules/branches/" + quote(name, safe="/"))
    ev["ruleset_rules"] = [r.get("type") for r in rules]
    if rules:
        return "repository ruleset rules apply to this branch", ev
    pulls = gh.paged("/pulls?state=open")
    ev["open_prs_seen"] = len(pulls)
    for side, label in (("head", "head"), ("base", "base")):
        nums = [p["number"] for p in pulls if p[side]["ref"] == name]
        if nums:
            return "%s of open PR(s) %s" % (label, ", ".join("#%s" % n for n in nums)), ev
    ev["compared_with_main_sha"] = gh.main_sha()
    cmp_ = gh.get("/compare/%s...%s" % (ev["compared_with_main_sha"], expected))
    ev["ahead_by"] = cmp_.get("ahead_by")
    if ev["ahead_by"] != 0:
        return "not proven contained in main (ahead_by=%s)" % ev["ahead_by"], ev
    return None, ev


def load_manifest(path):
    with open(path, encoding="utf-8") as f:
        m = json.load(f)
    names = [c["branch"] for c in m["candidates"]]
    if m.get("repository") != REPO:
        raise ValueError("manifest repository is not " + REPO)
    if len(names) != m.get("candidate_count") or len(names) != len(set(names)):
        raise ValueError("candidate_count mismatch or duplicate branches")
    if set(names) & set(NEVER_DELETE):
        raise ValueError("manifest contains a never-delete branch")
    return m


def save(report, path):
    report["counts"] = {k: len(report[k]) for k in
                        ("eligible", "rejected", "errors", "deleted", "not_evaluated")}
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


def delete_one(gh, name):
    try:
        status, _ = gh.call("/git/refs/heads/" + quote(name, safe="/"), "DELETE")
        sent = "HTTP %s" % status
    except ApiError as e:
        sent = str(e)
    try:
        still = gh.branch(name)
    except ApiError as e:
        return "unknown", "DELETE: %s; verification failed: %s" % (sent, e)
    if still is None and sent == "HTTP 204":
        return "deleted", "HTTP 204, then branch lookup returned 404"
    if still is None:
        return "unknown", "DELETE: %s; branch is now absent, cause not proven" % sent
    return "not_deleted", "DELETE: %s; branch still exists" % sent


def run(manifest="manifest.json", out="cleanup-results.json", execute=False,
        confirm_repo="", token="", api=API, log=print):
    # The REST delete-ref endpoint has no compare-and-delete/expected-SHA precondition.
    # A final PR/ruleset check still has a race window, so live deletion is disabled here.
    if execute and api == API:
        sys.exit("STOP: live GitHub deletion is disabled; use a read-only Dry Run.")
    m = load_manifest(manifest)
    if not token:
        sys.exit("STOP: set GITHUB_TOKEN (or GH_TOKEN). Never paste a token into chat.")
    if execute and confirm_repo != REPO:
        sys.exit("STOP: execute mode requires --confirm-repo " + REPO)
    gh = GitHub(api, REPO, token)
    items = m["candidates"]
    report = {"repository": REPO, "mode": "execute" if execute else "dry-run",
              "api": api, "started_at": now(), "finished_at": None,
              "run_status": "IN_PROGRESS", "stop_reason": None,
              "manifest_main_sha": m["main_sha_at_verification"], "live_main_sha": None,
              "candidates_total": len(items), "eligible": [], "rejected": [],
              "errors": [], "deleted": [],
              "not_evaluated": [c["branch"] for c in items]}
    save(report, out)

    def note(bucket, name, expected, reason, ev):
        report[bucket].append(dict(branch=name, expected_sha=expected, reason=reason, **ev))
        log("%-9s %s — %s" % (bucket.upper(), name, reason))

    def stop(why):
        report["run_status"], report["stop_reason"] = "BLOCKED", why
        log("STOP: " + why)

    try:
        report["live_main_sha"] = gh.main_sha()
        report["main_changed_since_audit"] = report["live_main_sha"] != report["manifest_main_sha"]
        report["backup_exists_before"] = gh.branch(NEVER_DELETE[1]) is not None
        report["open_prs_before"] = sorted(p["number"] for p in gh.paged("/pulls?state=open"))
        if execute and not report["backup_exists_before"]:
            stop("backup branch is missing; nothing will be deleted")
        else:
            for item in items:
                name, expected = item["branch"], item["expected_sha"]
                try:
                    reason, ev = check_branch(gh, name, expected)
                    if not reason and execute:
                        reason, ev = check_branch(gh, name, expected)
                        if reason:
                            reason = "pre-delete re-check: " + reason
                except (ApiError, KeyError, TypeError) as e:
                    note("errors", name, expected, str(e) or type(e).__name__, {"checked_at": now()})
                    report["not_evaluated"].remove(name)
                    save(report, out)
                    if execute or getattr(e, "fatal", True):
                        stop("API/connection error; remaining branches left untouched")
                        break
                    continue
                report["not_evaluated"].remove(name)
                if reason:
                    note("rejected", name, expected, reason, ev)
                else:
                    if execute:
                        # Reconfirm the recovery point immediately before every simulated delete.
                        backup = gh.branch(NEVER_DELETE[1])
                        if backup is None:
                            note("rejected", name, expected,
                                 "backup branch missing immediately before deletion", ev)
                            save(report, out)
                            stop("backup branch disappeared; remaining branches left untouched")
                            break
                    note("eligible", name, expected, "all checks passed", ev)
                    if execute:
                        outcome, detail = delete_one(gh, name)
                        if outcome == "deleted":
                            note("deleted", name, expected, detail, {"deleted_at": now()})
                        else:
                            note("errors", name, expected, detail, {"delete_outcome": outcome})
                            save(report, out)
                            stop("a deletion failed or could not be verified")
                            break
                    time.sleep(0.05)
                save(report, out)
        if report["run_status"] == "IN_PROGRESS":
            report["main_sha_after"] = gh.main_sha()
            report["backup_exists_after"] = gh.branch(NEVER_DELETE[1]) is not None
            report["open_prs_after"] = sorted(p["number"] for p in gh.paged("/pulls?state=open"))
            report["run_status"] = "COMPLETED_WITH_ERRORS" if report["errors"] else "COMPLETED"
    except (ApiError, KeyError, TypeError) as e:
        stop(str(e) or type(e).__name__)
    except KeyboardInterrupt:
        stop("interrupted by user")
    report["finished_at"] = now()
    save(report, out)
    log("\nStatus: %s  %s" % (report["run_status"], report["counts"]))
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default="manifest.json")
    ap.add_argument("--out", default="cleanup-results.json")
    ap.add_argument("--execute", action="store_true", help="Simulated only; live GitHub deletion is disabled")
    ap.add_argument("--confirm-repo", default="", help="Must equal owner/repo to execute simulated deletion")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    r = run(a.manifest, a.out, a.execute, a.confirm_repo, token)
    sys.exit(0 if r["run_status"] == "COMPLETED" else 2)


if __name__ == "__main__":
    main()
