# Local HTTPS Security Review — Owner-Approved Alternative Evidence Path

## Decision record

- Decision date: 2026-11-28
- Decision owner: repository owner / project owner
- Scope: PR #180 (HTTPS-only local runtime) and its directly dependent PR #188 (bounded local HTTPS request handling).
- Approval: the project owner explicitly approved this limited alternative evidence path in ChatGPT on 2026-11-28.
- Status: authorized for evidence collection and review; not a merge approval and not a claim that security has passed.

## Why this exception exists

An independent human security reviewer is not currently available to the project owner. For this narrowly scoped local-only remediation, the owner accepts a documented alternative review process. This is a governance exception, not an assertion that an AI review is independent or equivalent to an independent human assessment.

## Required alternative evidence path

All of the following are required on the exact final PR head:

1. **Internal adversarial review:** a documented, skeptical review of the complete changed code and relevant call paths, including concrete file/line findings, abuse cases, and disposition. This review must be labelled internal adversarial review; it must never be represented as independent human approval.
2. **Automated security checks:** run applicable independent static/security and dependency checks available to the repository (for example CodeQL, Bandit, Semgrep, dependency vulnerability audit, and OpenSSF Scorecard). Record which tools actually ran, exact versions/results, and any unavailable or inapplicable checks. A tool not configured or not run is NOT_RUN, not PASS.
3. **Exact-head CI:** PR CI Gate, Runtime Tests, and Mandatory Bug Hunt must each complete successfully on the exact final head SHA. Any new commit invalidates prior exact-head evidence.
4. **Operational local-runtime tests:** demonstrate real loopback HTTPS behavior, trusted-certificate success, untrusted/hostname-mismatch rejection, missing/invalid/duplicate token rejection, absence of a plaintext HTTP listener/fallback, and POST /v1/execute blocked before body consumption.
5. **Resource-exhaustion tests for PR #188:** run live slow-client/trickle-client and concurrency-saturation tests against the actual TLS server. Demonstrate that a slow client cannot monopolize the service, the worker cap is enforced, deadlines close stalled connections, and normal authenticated read-only requests remain serviceable. Unit mocks alone do not satisfy this gate.
6. **Evidence and residual-risk record:** record commands, environment, outcomes, exact SHAs, failures, and unresolved risks. Missing evidence remains NOT_RUN or BLOCKED.
7. **Owner acceptance:** after reviewing the evidence and residual risks, the project owner explicitly confirms acceptance for this local-only slice before any merge action is considered.

## Strict scope boundaries

This alternative path applies only to PR #180 and PR #188 for the loopback-only runtime bound to 127.0.0.1:8443.

It does NOT authorize:
- LAN, remote, public, or production exposure;
- binding to 0.0.0.0 or any non-loopback interface;
- plaintext HTTP, HTTP redirect, fallback, or a development exception;
- CAD/DWG writes or execution;
- enabling POST /v1/execute (it remains BLOCKED before body consumption);
- claiming operational certificate lifecycle, production secret management, Windows/AutoCAD host, or visual runtime as verified;
- legal compliance PASS or H-stage advancement;
- waiving review requirements for PR #189, PRs #184–187, or any other change;
- changing branch protection/rulesets, bypassing required checks, or self-approving a PR.

## Merge and future review policy

This decision does not merge either PR. The project owner must separately authorize any merge after all required evidence is complete and the exact-head CI gates are green. The active repository ruleset remains in force.

Any move beyond loopback/local-only scope, any runtime execution capability, or any materially different security boundary requires a fresh threat model and a new review decision. Independent human review should still be sought when practical, especially before remote or production exposure.

## Honest status vocabulary

- INTERNAL_REVIEW_COMPLETE: internal adversarial review finished; not independent approval.
- TOOL_CHECK_COMPLETED: named tool actually ran and its result is recorded.
- LIVE_TEST_PASS: named operational test actually ran and passed.
- NOT_RUN: evidence has not been collected.
- BLOCKED: a required condition failed or remains unresolved.
- OWNER_ACCEPTED: the owner explicitly accepted the documented residual risk for this limited scope only.

No aggregate security PASS may be claimed while a required item is NOT_RUN or BLOCKED.

## Automated security scan evidence — 2026-12-04

Exact scanned code-bearing head: c2ec1dff5534134a3508e367ade1b95ea121e71e.

- CodeQL Python Analysis: SUCCESS; CodeQL CLI 2.27.6 and Python query pack 1.9.2 completed and SARIF results were uploaded. This records successful execution and upload; it does not assert zero findings. The code-scanning alert count was not separately retrieved in this review.
- Bandit 1.9.4: SUCCESS at the medium/high severity gate; 0 medium and 0 high findings. The full low-severity report contains 9 low findings, all reviewed for triage:
  - B404/B603 at runtime/cad_conversion/oda_file_converter.py:10 and :128: external ODA executable invocation. The command is an argument list with no shell=True, a configured executable, staged single-file input, and a bounded timeout. Treat executable-path configuration as trusted operator configuration; do not expose it to untrusted input.
  - B110 at runtime/native_drawing_evidence.py:90 and runtime/real_visual_runtime.py:74: optional metadata/layout extraction failures are swallowed. These paths only remove optional evidence; they do not create PASS or authorize edits. Missing evidence remains unresolved/UNKNOWN. Consider structured diagnostic logging in a later observability task.
  - B101 at runtime/test_runner.py:11, :12, :15, :16: smoke-test assertions can be removed under optimized Python. The CI invokes the runner without optimization; replacing these with explicit checks is a low-priority test-harness cleanup.
  - B105 at runtime/workflow_guard.py:48: the literal "PASS" is an API/audit state label, not a credential; this is a false positive.
- pip-audit 2.10.1: SUCCESS; no known vulnerabilities found in requirements.txt at scan time.
- Exact-head required checks on this SHA: PR CI Gate SUCCESS, Runtime Tests SUCCESS, Mandatory Bug Hunt SUCCESS.
- AgentShield pilot: SUCCESS, advisory-only and not a substitute for runtime scanning.

Residual: CodeQL SARIF findings still require review in GitHub's code-scanning view; the run success alone is not a clean-scan attestation. The 9 low Bandit items are recorded above and are not medium/high findings. No operational certificate/secret lifecycle, Windows/AutoCAD host, visual runtime, or remote-access test is implied by these scans.

## Final exact-head refresh — 2026-12-04

The evidence-only refresh commit f9e1af4af8fe21c4339c09a5b1aeda7d080e1ede also completed the required PR CI Gate, Runtime Tests, Mandatory Bug Hunt, CodeQL Python Analysis, Bandit and Dependency Audit, and AgentShield pilot successfully. The CodeQL Python workflow uploaded SARIF successfully; this record does not infer a zero-alert result from upload success. The separate GitHub Advanced Security CodeQL check on this PR completed successfully. No merge or owner acceptance is implied.
