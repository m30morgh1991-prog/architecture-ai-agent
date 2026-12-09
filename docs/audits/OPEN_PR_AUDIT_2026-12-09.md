# Open Pull Request Audit — 2026-12-09

## Audit basis

- Repository: `m30morgh1991-prog/architecture-ai-agent`
- Current `main`: `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b`.
- Open pull requests observed: 35.
- Branch inventory: 191 visible branches were returned across two pages; a third-page query returned zero additional branches.
- This is a read-only dependency/status audit plus a documentation-only checkpoint. No merge, branch deletion, force-push, ruleset change, Golden DWG mutation, or H-stage advancement was performed.

## Verified health evidence

- Scheduled Governance Health Check run #48232271976 completed/success on 2026-12-09 for event SHA `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b`.
- Runtime smoke tests passed.
- Full unittest suite: 510 passed.
- Bug Hunt governance tests: 10 passed.
- This does not establish H100 semantic acceptance, Golden DWG regression acceptance, Visual Runtime, Windows/AutoCAD runtime, or security readiness. Mainline P0 HTTP exposure remains unresolved until security integration and post-merge verification.

## Highest-priority security lane

| PR | Purpose | Observed state | Required next action |
|---|---|---|---|
| #180 | HTTPS-only, loopback-only runtime; blocked execution endpoint | Open; exact head `109815f99005ba7024f0c80a5e48afae0499455a`; PR CI, Runtime, Bug Hunt, CodeQL, Bandit/pip-audit, AgentShield completed/success | Owner must accept documented local-only residual risks and separately authorize merge. No self-approval or bypass. |
| #188 | Bounded HTTPS concurrency, inactivity timeout and absolute deadline | Open; exact head `2081961799f907c19a81bf0ab8e629c810f81bdf`; same five automated workflow groups completed/success | Keep stacked on #180. Reconcile after #180 is resolved; rerun exact-head checks. |
| #189 | Fail-closed idempotency terminal-state recognition | Open; exact-head PR CI, Runtime, Bug Hunt and security scan workflows completed/success | Normal review required; outside the #180/#188 alternative-review exception. |
| #185 | Explicit fail-closed error-code allowlist | Open; exact-head PR CI, Runtime, Bug Hunt and security scans completed/success | Normal review required; outside the #180/#188 alternative-review exception. |
| #186 | Prevent boolean authorization from unlocking LOCKED elements | Open; exact-head PR CI, Runtime, Bug Hunt and security scans completed/success | Normal review required; preserve LOCKED invariant. |
| #187 | Prevent rejected project versions becoming active | Open; exact-head PR CI, Runtime, Bug Hunt and security scans completed/success | Normal review required; preserve workspace lifecycle invariants. |
| #184 | Reject invalid/non-finite detector confidence | Open; exact-head PR CI, Runtime and Bug Hunt completed/success | Normal review required; keep invalid confidence UNKNOWN. |
| #183 | Offline heuristic security invariant linter | Open; exact-head PR CI, Runtime and Bug Hunt completed/success | Keep advisory-only; do not treat clean output as a security PASS or wire into CI without separate review. |

### Security dependency findings

- PR #180 is based directly on current main.
- PR #188's base is an earlier #180 commit. Compared with the latest #180 head, #188 is 11 commits ahead / 4 behind, merge base `8148b7f93d1c2e66e760ee3ac0177b3eeda7be1d`. Its runtime-security workflow and local security-review documentation require reconciliation before a merge decision.
- PR #189 is also stacked on an earlier #180 head (base `7c82337b61929fd4e6d7a05cc0dd5c085d601d6c`).
- PRs #185–187 are stacked on an earlier #180 head (base `f9e1af4af8fe21c4339c09a5b1aeda7d080e1ede`).
- PRs #171–174 and #150–154 are legacy runtime stacks. Do not merge these independently ahead of the current #180/#188 remediation path.
- PR #180's internal adversarial review explicitly records the synchronous-server slow-client weakness and treats #180/#188 as one local-runtime release unit. PR #188's live test suite covers stalled/trickle clients, deadline enforcement, worker saturation/recovery and healthy-client responsiveness. The configured resource limits remain initial conservative values, not Windows/AutoCAD or production capacity benchmarks.
- The process-wide bearer token is not scoped authorization; token entropy/storage/rotation and certificate/key lifecycle require operator evidence. Remote/LAN/public access, browser exposure, CAD writes and POST execution remain disabled/blocked.

## Product and architecture PRs

| PR | Area | Observed assessment |
|---|---|---|
| #193 | Architectural Client Brief & Requirements Analysis | Current-main documentation PR; exact-head PR CI, Runtime and Bug Hunt completed/success. Defines requirements only; no runtime intake engine is implemented. |
| #191 | Selected Superpowers engineering practices | Current-main documentation PR; exact-head PR CI, Runtime and Bug Hunt completed/success. Methodology only; no runtime dependency or security assurance. |
| #169 | H101 GeometryReference binding | H101 remains locked; branch is based on an older main SHA. Do not merge or use to advance H101 before H100 acceptance. |
| #168 | Advisory space-program fit diagnostics | Advisory-only; based on an older main SHA. Must remain separate from approval, legal compliance and execution authority. |
| #127 | Golden DWG geometry-coordinate evidence | Based on older main; requires refresh and exact Golden regression. Golden DWGs remain immutable. |
| #128 | Review reporting, input completeness, PlanModel revision diff | Based on older main; refresh and review contracts before considering integration. |
| #129 | Autodesk DWG extractor / layer-aware evidence | Based on older main; review as a read-only evidence adapter. |
| #130 | Autodesk snapshot fail-closed correction | Depends on #129 and is not currently mergeable; preserve dependency and refresh both before consideration. |
| #132 | AutoCAD 2020 host target | Depends on #130; old stack, not a current runtime readiness claim. |

## CAD and research stacks

- PRs #155 → #156 → #157 → #158 form a sequential CAD/DXF comparison stack (layout/viewport/UCS → text/dimension styles → XData/extension dictionaries → proxy inventory). Their base branches are chained and old. Do not merge any child independently; refresh the complete dependency chain and rerun regression.
- PR #149 is an isolated DWG-to-DXF converter probe, based on old main. Keep as a pilot; it does not authorize native DWG editing or become a runtime dependency without a separate compatibility/license/evidence review.
- PR #139 is older AEC/CAD research and requires relevance/licensing review before adoption.
- PR #119 is an older Shiraz parking/regulation source audit. Do not revive the discontinued routine regulatory-monitoring task or promote research notes into executable compliance rules.

## Regulatory and documentation PRs

- PR #190 and #192 are regulation-watch documentation PRs. They do not create executable compliance rules. PR #192 currently reports `mergeable=false`; resolve the conflict and recheck source validity only if the project owner decides this research is still needed.
- PR #195 is the current durable-state checkpoint and remains open/unmerged. The previous documented head `3d610adc64c838516bf4bb3ebc62ef4847a58be4` passed PR CI Gate, Runtime Tests and Mandatory Bug Hunt; a later documentation-only audit update changed the head. Always use the live PR's current exact head/checks for readiness; do not carry earlier results forward.
- PR #193 and #191 also remain open despite green checks; checks are not merge authorization.

## Mainline and H-stage status

- Mainline remains at `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b`; the latest code-bearing mainline SHA recorded is `9cc514598e35b34d4760e27fe6320e21e985970b`.
- Mainline P0 security is NOT FIXED until #180/#188 are integrated and post-merge exact-SHA checks are green.
- H100 remains ACTIVE; H101 remains LOCKED.
- Golden DWGs `bagheri7.dwg` and `afifiiiii.end.edit3.dwg` remain immutable.
- PlanModel + ConstraintMap + ApprovedChangePlan remain the source of truth. No image-only or client-supplied state is promoted to authority.

## Recommended execution order

1. Obtain the project owner's explicit acceptance/rejection of the documented local-only residual risks for #180/#188 and separate merge authorization. Do not merge without it.
2. If #180 is authorized and integrated, verify post-merge main CI, then reconcile #188 onto the resulting main and rerun all exact-head checks and live HTTPS resource tests.
3. Review #184, #185–187 and #189 as separate normal security PRs; do not extend the #180/#188 review exception to them.
4. Review #193's client-brief requirements against the existing intake and PlanModel/ConstraintMap boundaries; implementation requires a separate test-backed plan.
5. Refresh the H100-relevant Golden/CAD evidence branches against current main, preserve immutable fixtures, and run exact-head Golden regression before any H101 transition.
6. Triage legacy/obsolete stacks only after dependencies are mapped. Close as superseded only with explicit owner authorization; do not mass-delete branches.

## Audit limitations

- This audit reviewed all 35 open PR titles, base/head metadata and dependency chains, plus patches and exact-head workflow evidence for the priority security, product and documentation PRs listed above. It was not a full line-by-line code audit of every changed file in all 35 PRs.
- GitHub Actions success is evidence only for the workflow's actual steps. AgentShield and CodeQL workflow success do not mean zero findings; scheduled health checks do not prove Golden semantic truth or production security.
- No local Windows/AutoCAD execution, Visual Runtime, external provider execution, production deployment, or live CAD write test was performed.
