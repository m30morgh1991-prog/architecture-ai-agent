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


## Branch-value and dependency classification — 2026-12-09

### Inventory interpretation

The live snapshot contains **191 branch refs including main** and **35 open PRs**. Branch/PR associations overlap: one reused branch name has both merged-PR history and the current open regulatory-watch PR.

- 35 branch refs are heads of open PRs.
- 117 merged PR records map to 115 distinct branch refs.
- 34 closed-unmerged PR records map to 34 branch refs.
- 7 branch refs have no PR association.
- main is the protected default branch.
- No branch was deleted, no PR was closed, and no branch was force-pushed in this audit.

GitHub ahead/behind counts are commit-graph information, not a measure of unique surviving functionality. Squash-merged work can make an old branch look ahead even when its changes are represented on main. Use PR merge history, tree diffs, changed-file overlap, and current-main file presence together.

### Open PR value and disposition

| PR | Value | Dependency / overlap | Recommended disposition |
|---|---|---|---|
| #195 | High — durable state and audit record | Direct from main; shares PROJECT_STATE.md and MASTER_HANDOFF.md with #193 | Documentation candidate. Current exact-head checks were successful before this audit extension. Keep open; merge only with owner authorization. |
| #193 | High — client requirements workflow | Direct from main; same two state files as #195 | Documentation candidate; review the combined state-file result with #195. Requirements only; no runtime intake engine. |
| #191 | Medium — engineering workflow policy | Direct from main; no code overlap with #195/#193 | Independent documentation candidate; no runtime dependency or security assurance. |
| #180 | Critical — HTTPS-only loopback runtime and blocked execution endpoint | Direct from current main; base for #188 and newer security children | Priority security release candidate. Exact-head PR CI, Runtime, Bug Hunt and security workflow groups were successful. Owner acceptance of local-only residual risks and separate merge authorization remain outstanding. |
| #188 | Critical — bounded HTTPS concurrency and deadlines | Stacked on an earlier #180 head; 11 commits ahead / 4 behind latest #180 head at recorded comparison | Reconcile only after #180 is resolved; rerun exact-head checks and live TLS resource tests. |
| #189 | High — fail-closed idempotency terminal states | Stacked on earlier #180; current comparison is diverged (7 ahead / 5 behind) | Reconcile after #180; normal independent review required. |
| #185 | High — explicit error-code allowlist | Stacked on earlier #180; 7 ahead / 1 behind current #180 | Preserve; reconcile after #180 and obtain normal review. |
| #186 | High — prevent boolean authorization bypass of LOCKED elements | Stacked on earlier #180; 9 ahead / 1 behind current #180 | Preserve; reconcile after #180 and obtain normal review. |
| #187 | High — rejected project versions cannot become active | Stacked on earlier #180; 9 ahead / 1 behind current #180 | Preserve; reconcile after #180 and obtain normal review. |
| #184 | High — invalid/non-finite detector confidence remains fail-closed | Direct from current main; exact-head CI, Runtime and Bug Hunt successful | Strong independent security candidate; normal review required. |
| #183 | Low/Medium — offline invariant linter | Direct from current main; exact-head CI, Runtime and Bug Hunt successful | Advisory-only. A clean heuristic result is not a security PASS and must not be wired into a gate without separate review. |
| #190 | Low — dated Shiraz/Fars regulation research | Direct from current main; research-only | Do not resume recurring monitoring. Retain as historical research until source validity and continued need are reviewed. |
| #192 | Low — dated Shiraz/Fars regulation research | Direct from current main; currently mergeable=false; branch name also has earlier merged history | Do not merge or resolve conflict merely to clear the queue. Retain as historical research only. |
| #171–#174 | Low as active PRs — legacy HTTP/HTTPS stack | Old chained runtime/security sequence; overlaps current #180 implementation | Superseded as an integration path by direct-to-current-main #180. Do not merge independently. |
| #169 | Medium future value, currently blocked — H101 GeometryReference binding | H101 branch; stale main base | Keep H101 locked. Do not merge or advance before H100 acceptance. |
| #168 | Medium — advisory space-program fit diagnostics | Old main base (14 commits behind); implementation absent from current main | Potential future product value, but advisory-only. Review after security/H100 priorities; never use as compliance or approval authority. |
| #127 | High — read-only Golden DWG coordinate evidence | Old main base (20 behind); overlaps #129 in four files: dwg_geometry_evidence.py, dwg_semantic_evidence.py, export_golden_dwg_evidence.py, and test_dwg_geometry_evidence.py | Valuable H100 evidence work. Exact-head PR CI, Runtime, Bug Hunt and Golden evidence-export checks were successful. Reconcile jointly with #129; do not integrate either independently. |
| #128 | High — review reporting, input completeness and PlanModel revision diff | Old main base (20 behind); its three new runtime modules are absent from current main | Valuable review/version-control capability. Refresh and review contracts before considering integration. |
| #129 | High — read-only Autodesk DWG evidence adapter | Old main base (20 behind); overlaps #127; parent of #130 | Valuable adapter candidate, not a new source of truth. Reconcile with #127 and inspect the whole adapter contract. Actual AutoCAD host validation is not established by generic CI. |
| #130 | High safety value — rejects unverified AutoCAD snapshot claims | Depends on #129; currently mergeable=false | Do not separate from #129. Preserve the fail-closed correction and resolve the parent/branch conflict before reconsideration. |
| #132 | Medium/High — AutoCAD 2020 host target | Depends on #130; static compatibility contract checks succeeded | Relevant to the planned AutoCAD 2020 environment. Real AutoCAD 2020 build and in-host NETLOAD smoke test remain NOT_RUN. |
| #155 | Medium tooling value — DXF layout/viewport/UCS comparison | Base is the merged fix/cad-reader-text-resilience-v0.5 branch | First member of sequential CAD comparison chain. Optional regression tooling, not MVP runtime. |
| #156 | Medium tooling value — DXF text/dimension styles | Depends on #155 | Keep in sequence; do not merge independently. |
| #157 | Medium tooling value — XData/extension dictionaries | Depends on #156 | Keep in sequence; do not merge independently. |
| #158 | Medium tooling value — opaque proxy inventory | Depends on #157 | Last member of chain. All four PR heads had successful PR CI, Runtime and Bug Hunt checks, but the chain is stale and must be refreshed and regression-tested as a unit. |
| #150–#154 | Low as separate merge candidates — older runtime hardening sequence | Old stack across audit/idempotency/response serialization/request guards; overlapping runtime boundaries now ported into #180 | Do not merge old branches independently. Retire only after confirming #180/#188 and remaining security PRs preserve each required behavior. |
| #149 | Low/Medium — isolated acadrust DWG-to-DXF pilot | 45 commits ahead / 16 behind current main in recorded comparison; isolated pilot | Keep isolated. No production conversion dependency. Require license review and measured Golden fidelity; failed ezdwg experiment #131 does not prove acadrust is safe. |
| #139 | Low/Medium — open-source AEC/CAD research | Old base (17 behind) | Research reference only. Recheck licensing and relevance before adopting code, datasets or runtime dependencies. |
| #119 | Low — historical Shiraz parking-rule source audit | Old base (25 behind) | Reference only. Do not revive discontinued monitoring or promote candidate notes into executable compliance rules. |

### Explicit dependency and overlap graph

- #180 → #188 (strict order; #188 is not ready before the final #180 result).
- #180 → #189, #185, #186, #187 (reconcile all against final base; each remains under normal review, outside the narrow #180/#188 alternative-review exception).
- #195 ↔ #193 (both edit PROJECT_STATE.md and MASTER_HANDOFF.md; review combined content before integrating either sequence).
- #127 ↔ #129 (four overlapping Golden-evidence files; branches diverged from the same old base by 19/51 commits in the comparison). Select one canonical exporter and reconcile the other as a dependent change.
- #129 → #130 → #132 (Autodesk adapter → snapshot-binding fail-closed correction → AutoCAD 2020 host target).
- #155 → #156 → #157 → #158 (sequential DXF comparator metadata stack).
- #150 → #151 → #152 → #154 and legacy #171–#174 are old runtime/security paths; do not merge independently ahead of #180.

### Closed-unmerged PR branches: value and retention decision

| PR(s) | Work | Value and decision |
|---|---|---|
| #177 | AI tool registry roadmap | Superseded by merged #179; do not merge duplicate. |
| #176 | Earlier HTTPS runtime port | Superseded by current-main #180; do not merge. Preserve review history and residual-risk evidence. |
| #175, #170 | Dated regulation-watch reports | Historical only; no recurring monitoring and no executable rules. |
| #147, #133, #110, #100, #63 | Older state/governance checkpoints | Historical snapshots superseded by later durable checkpoints. Preserve until backup/retention review; do not merge as current state. |
| #131 | ezdwg Golden DWG→DXF fidelity experiment | Failed negative evidence: tested conversion omitted most source entities. Never promote ezdwg as a trusted production converter; preserve this failure record. |
| #123 | Earlier Golden geometry exporter | Review found incomplete LINE/ARC/CIRCLE coordinates could be marked SUPPORTED. Keep as negative evidence; #127 is the newer candidate and still needs reconciliation. |
| #117 | AgentShield pilot | Superseded by merged #118; no duplicate integration. |
| #106, #108 | Independent-runner safety policy | Superseded by merged #109. Current runner remains policy/health-check oriented; no verified autonomous execution provider is implied. |
| #105 | Initial scheduled governance health check | Superseded by later merged refreshes (#107/#109); current scheduled workflow has a successful 2026-12-09 run. |
| #99, #98, #94 | H100 scale/unit evidence branches | Superseded by #103 and #102 current-main replacements. Do not remerge stale branches; preserve UNKNOWN when effective units are not proven. |
| #97, #95, #92 | Architectural book / educational drawing research | Superseded by later clean-base replacements (#96/#101). Retain merged research results, not duplicate branches. |
| #64 | Earlier H100 drawing/dimension semantics | Closed explicitly as superseded by later mainline work. Do not reopen stale branch; verify any remaining dimension-provenance gap against current H100 contracts rather than importing old implementation wholesale. |
| #67, #62 | External-agent roadmap and design-exam research | Research references only; no runtime authority. Keep only while useful to current H100/H101 roadmap. |
| #50, #47, #44 | Earlier H91/H90/H89 validation integrations | Closed as superseded by later verified mainline work. Do not merge stale implementations. |
| #45, #42 | Earlier H87 parser/header compatibility fixes | Superseded by current mainline compatibility work; do not merge old fixes again. |
| #28 | Relation-aware impact hardening | Closed as superseded by later mainline work. Reopen requirement only if a current impact_analysis.py gap is demonstrated by regression. |
| #22, #21, #18, #15 | Earlier BIM-ready, rule-engine, ChangeRequest and PlanModel/ConstraintMap stages | Closed as superseded by later mainline contracts/stages; do not merge old stage branches. H101 remains locked. |

### Seven branches with no current PR association

- backup/2026-11-23-c58b2f0 — backup snapshot; preserve.
- checkpoint/comprehensive-2026-10-08-h100-golden-regression-green — historical H100 regression checkpoint; preserve as evidence, not current Green.
- checkpoint/live-state-refresh-2026-10-10 — historical state checkpoint; preserve until retention review.
- chore/daily-backup-2026-10-05 — old backup; retention candidate, not feature work.
- docs/current-state-h79-gate — historical H79 documentation; no current authority.
- docs/https-transport-security-contract-mainline — historical contract snapshot; compare with current main before cleanup.
- feat/h70-plan-model-reconstruction — earlier H70 implementation branch without an associated PR; likely superseded by merged H70 v2, but compare before deleting.

### Cleanup policy

- Do not mass-delete branches.
- The 115 refs with merged-PR history are cleanup candidates only after confirming they are not the base of an open PR, workflow trigger, release/checkpoint reference, or needed audit artifact.
- Keep backup and checkpoint refs until a separate retention decision confirms their evidence is persisted elsewhere.
- For closed-unmerged branches, retain negative evidence and superseded rationale; do not reopen or merge merely to reduce branch count.
- First resolve open dependency chains, then archive/delete only individually verified redundant refs. No deletion or PR closure is authorized by this audit.

### Updated safe execution order

1. Keep #195 documentation checkpoint open; its exact-head CI must be rerun after this audit extension.
2. Review combined state-file diff for #195 and #193; keep #191 independent. No merge without owner authorization.
3. Obtain outstanding local-only residual-risk acceptance and separate merge authorization for #180. Verify post-merge exact-SHA main checks if authorized.
4. Reconcile #188 and #189/#185–#187 against final #180; rerun exact-head gates and required live HTTPS tests.
5. Review #184 independently; keep #183 advisory-only.
6. Reconcile #127 and #129 into one canonical Golden evidence path; refresh #128; then resolve #130 and #132 in dependency order. Do not mutate Golden DWG originals.
7. Only after H100 evidence contracts and real Golden regression are accepted may H101 be reconsidered.
8. Keep #155–#158 and #149 isolated as optional CAD conversion/comparison tooling; no MVP runtime adoption.
9. Close/clean obsolete branches only after owner-controlled decision and per-branch retention checks.


### Focused code-level follow-up — #127 / #129 / #130

A focused read of the current branch files and test names refines the earlier overlap assessment:

- The #129 branch contains the same read-only entity-coordinate extraction family as #127 (LINE, LWPOLYLINE, ARC, CIRCLE, ELLIPSE, SPLINE), entity-specific completeness checks, coordinate-frame UNKNOWN status, and CSV evidence serialization.
- The #129 version additionally rejects boolean numeric coordinate/geometry values and has a test for that case; its unit-evidence tests distinguish declared INSUNITS from parser-reported units. Its focused geometry test set covers the partial-coordinate failure previously found in #123 and covered by #127.
- Therefore #129 is currently the stronger canonical candidate for the shared Golden geometry exporter. Treat #127 as a likely duplicate/superseded candidate, not a second independent integration. Keep #127 open only until #129 is refreshed and its full exact-head evidence confirms the behavior is retained; then propose closing #127 as superseded (owner authorization still required).
- The #129 Autodesk adapter already returns NEEDS_REVIEW when disk-hash continuity is present but in-memory Database-to-disk binding is not independently proven. #130 adds a specific regression for a forged exporter VERIFIED claim and an explicit acceptance note. This is useful, but #130 is 3 commits ahead / 29 behind the current #129 branch in the latest comparison and is not mergeable; refresh it onto the current #129 head before treating its test as current.
- #132 remains downstream of #130 and still has no real AutoCAD 2020 host build or NETLOAD evidence.
- #128 is independent of the Golden exporter overlap. Its three modules add 46 focused tests for report aggregation, input completeness, and PlanModel revision comparison, but the PR explicitly does not wire these helpers into the runtime pipeline. Treat it as a high-value contract candidate, not as an implemented end-to-end feature.

## Live repository refresh — 2026-12-18

This section supersedes the 2026-12-09 *live counts and dispositions* below where they differ. The 2026-12-09 inventory remains preserved as historical evidence.

### Current inventory and actions

- Rechecked all visible branch refs: 191 total across two pages; a third-page query returned zero additional branches.
- Rechecked the open-PR queue: 35 before cleanup; 12 PRs were closed as superseded, historical, or not planned; 23 remain open.
- Closed PRs: #119, #139, #149, #150, #151, #152, #154, #171, #172, #174, #190, #192.
- A disposition comment was added to each closed PR. All 12 source branches were retained; no branch ref was deleted, no PR was merged, no force-push was made, and no H-stage was advanced.
- Current open PR numbers: #195, #188, #180, #187, #186, #185, #189, #193, #191, #184, #183, #169, #173, #168, #158, #157, #156, #155, #129, #127, #128, #130, #132.

### Exact-head evidence refreshed

- #180 head `109815f99005ba7024f0c80a5e48afae0499455a`: PR CI Gate, Runtime Tests, Mandatory Bug Hunt, Runtime Security Scans, and AgentShield pilot completed/success.
- #188 head `2081961799f907c19a81bf0ab8e629c810f81bdf`: the same workflow groups completed/success. It remains 11 commits ahead / 4 behind #180 and must be reconciled only after #180 is resolved.
- #184, #183, #189, #185, #186, and #187 exact heads: all observed PR CI, Runtime Tests, and Bug Hunt checks completed/success; the applicable security scans also completed/success for #185–#189. Green checks are not merge authorization.
- #127, #129, #130, and #132 exact heads: PR CI, Runtime Tests, Bug Hunt, and their applicable Golden evidence/host-contract workflows completed/success. This does not establish a real AutoCAD host run or semantic Golden acceptance.
- #155–#158 exact heads: PR CI, Runtime Tests, and Bug Hunt completed/success on each PR. They remain a sequential optional tooling stack.
- #193 and #191 exact heads: PR CI, Runtime Tests, and Bug Hunt completed/success.
- #149's dedicated acadrust DWG-to-DXF pilot workflow completed/failure; its PR was closed as an isolated experiment. #192 had no workflow runs and was non-mergeable before closure.
- #195 exact head `246bf4e09e913955f995cc2fc60fe94c21e0e4fb` had PR CI, Runtime Tests, and Bug Hunt completed/success before this refresh commit. The new head created by this refresh requires fresh exact-head checks.

### Dependency and disposition updates

- #180 remains the primary current-main HTTPS-only candidate. Mainline P0 security remains NOT FIXED until an authorized integration and post-merge exact-SHA verification.
- #188 is dependent on #180. #189, #185, #186, and #187 also require reconciliation against their final base and normal independent review.
- #173 remains open as the consolidated legacy runtime fallback. Old component PRs #150–#154 and containment PR #171 were closed; #174 and the v1 contract #172 were closed as superseded by the current-main #180/#188 lane.
- #193 and #195 both modify `PROJECT_STATE.md` and `MASTER_HANDOFF.md`. Their content must be reconciled as one durable state result; do not merge both independently without resolving the shared-file overlap.
- #129 remains the stronger canonical Golden evidence candidate over #127, but both are retained until #129 is refreshed and the shared geometry behavior is verified. #130 must be refreshed onto the final #129 head before #132 is considered.
- #155 → #156 → #157 → #158 remains sequential and optional; no MVP runtime adoption is authorized.
- #168 is advisory-only and stale against main; #128 is a valuable contract candidate but is not wired into the runtime pipeline. #169 remains H101-locked.
- Regulatory research PRs #119, #190, and #192 were closed as historical/reference work. No recurring monitoring or executable-rule promotion is reactivated.

### Next safe sequence

1. Reconcile #193 with #195's state-file changes and rerun exact-head checks on the final durable documentation head.
2. Obtain explicit owner acceptance of #180/#188 residual risks and separate merge authorization; do not merge automatically.
3. If authorized, integrate #180 and verify post-merge main checks, then reconcile #188 and its live HTTPS resource tests.
4. Rebase/review #189 and #185–#187 against the final security base.
5. Refresh #129 as the canonical Golden evidence path; reconcile #127/#130/#132 in dependency order and preserve immutable Golden DWGs.
6. Keep #155–#158 isolated as optional tooling; revisit #128/#168 only after the security and H100 evidence lanes.
7. Perform branch-ref deletion only after a separate per-branch retention/dependency check. Closed PR branches remain available pending that review.

### Verification boundary

This refresh is documentation/governance only. It does not claim that any closed PR's changes are merged into main, that the branch count has decreased, that mainline P0 security is fixed, or that H100/H101 acceptance has changed.


---

## Live follow-up refresh — 2026-12-18 (after conflict reconciliation)

### Current inventory
- Branch refs: 191 (100 on page 1, 91 on page 2). Open PRs: 21.
- Closed unmerged PRs: #119, #139, #149, #150, #151, #152, #154, #171, #172, #174, #190, #192, #127, #193 (14 total). All have disposition comments. No PR merge occurred.
- Forty-four branch refs were revalidated as present and without a current open PR head. They remain deletion candidates only; the connected GitHub toolset exposes no branch/ref deletion action, so no ref was deleted. Total refs remain 191.

### Resolved overlaps
- **#193 / #195:** Full #193 requirements specification and accepted requirement were ported into #195's documentation branch. Exact head `363cedba030f8db126967a3e79bf61619cbe9abf` passed Runtime Tests, PR CI Gate and Bug Hunt Gate. #193 was then closed unmerged as superseded. #195 remains open and is a documentation merge candidate, pending normal authorization.
- **#127 / #129:** Side-by-side comparison found #129 preserves the entity-specific geometry CSV evidence and regression test, while adding stricter boolean/degree validation and scale/unit/layer evidence. #127 was closed unmerged as superseded. #129 is canonical but its base is stale.

### Security lane
- #180 exact head `109815f99005ba7024f0c80a5e48afae0499455a`: PR CI, Runtime Tests, Bug Hunt, Runtime Security Scans and AgentShield pilot completed/success. The 2026-11-28 owner-approved alternative evidence path supersedes the older request for independent human review for this local-only #180/#188 pair, but does not replace explicit owner acceptance of final residual risks or separate merge authorization.
- #180 alone is not operationally resilient against slow-client resource exhaustion. #188 is the intended dependent fix and remains 11 commits ahead / 4 behind #180, merge base `8148b7f93d1c2e66e760ee3ac0177b3eeda7be1d`. Keep #188 stacked until #180 is resolved; then rebase/reconcile and rerun all exact-head gates and live slow-client, trickle-deadline, worker-cap, saturation/recovery and healthy-client tests.
- Mainline P0 remains NOT FIXED until integration and post-merge verification. Remote/LAN/browser exposure, CAD writes and POST execution remain disabled.

### Golden chain
- #129 is the canonical evidence candidate. #130 currently uses old #129 base SHA `4924622886aa00d7f1c039e010269b7d47f7c359`; relative to current #129 it is 3 ahead / 29 behind and GitHub reports mergeable=false. Reconcile #129, then rebase/retest #130, then rebase/retest #132 on the new #130 head.
- #132 currently stacks on the inspected #130 head. Its AutoCAD 2020 compatibility workflow is a contract test, not proof of a real Windows/AutoCAD host or visual runtime PASS.
- #155 → #156 → #157 → #158 remains a sequential optional CAD comparison stack, outside MVP; do not merge it as independent parallel PRs.

### Merge recommendations
1. #195 — recommend merge after final read-back and user authorization; its exact-head CI is green and it contains the reconciled #193 requirement.
2. #180 — first security integration candidate only after explicit owner acceptance of local-only residual risks and separate merge authorization; keep runtime deployment disabled until #188 is reconciled and validated.
3. #188 — after #180, rebase/reconcile and rerun exact-head + live operational checks; separate owner acceptance/authorization required.
4. #185, #186, #187, #189 — review/rebase individually onto the post-#180 main; preserve exact-head CI. #189 touches idempotency also changed by #180, so inspect its diff carefully.
5. #184 — independent detector-confidence hardening candidate; rebase to current main and rerun CI before merge.
6. #183 — advisory-only invariant-linter pilot; do not wire into mandatory CI without a separate false-positive/coverage review.
7. #191 — documentation-only engineering-practice adoption candidate; review scope and avoid implying tool installation.
8. #129 → #130 → #132 — only after security lane; reconcile and test sequentially. #129 first, then #130, then #132.
9. #128 — keep as an independent review-contract/input-completeness candidate; architecture review and exact-head CI required.
10. #168 — keep advisory-only/draft; defer until after P0 and a refreshed base.
11. #169 — do not merge; H101 remains locked.
12. #173 — legacy runtime stack; do not merge independently ahead of #180; close as superseded after the security lane is accepted.
13. #155–#158 — keep parked outside MVP; only revisit as one sequential optional stack.

No merge, branch deletion, force-push, protection change, H-stage advancement or Golden DWG modification is authorized by this audit. H100 ACTIVE; H101 LOCKED.


### Exact branch-ref deletion candidates (44)

The following refs were revalidated on 2026-12-18. Each is present, has no current open PR as its head, and is not the base of any current open PR. They have no commits ahead of `main` in the previous compare audit. These are deletion candidates, not deleted refs. The connected GitHub action set has no branch/ref deletion operation, so the refs remain intact pending an authorized deletion mechanism.

- `checkpoint/comprehensive-2026-10-08-h100-golden-regression-green`
- `checkpoint/h100-pr86-state`
- `checkpoint/h100-pr88-state`
- `checkpoint/live-state-refresh-2026-10-10`
- `chore/h97-state-sync`
- `chore/h98-state-sync`
- `chore/persist-h100-pr76-checkpoint`
- `chore/persist-h100-ug04-checkpoint`
- `chore/persist-h100-ug06-checkpoint`
- `feat/h62-space-model-contract`
- `feat/h63-plan-model-space-integration`
- `feat/h64-space-extraction-evidence`
- `feat/h67-space-topology-normalization`
- `feat/h68-architectural-element-detection`
- `feat/h88-before-after-detection`
- `feat/h89-runtime-before-after-integration-v2`
- `feat/h90-post-edit-diff-integration-v2`
- `feat/h91-final-validation-contract-v2`
- `feat/h92-final-validation-bypass-guard`
- `feat/h93-audit-idempotency-evidence`
- `feat/h94-visual-dwg-evidence-hardening`
- `feat/h96-release-gate-evidence`
- `feat/h97-runtime-evidence-integration`
- `feat/h98-plan-understanding-core`
- `feat/h99-architectural-relations`
- `feat/h100-input-source-boundary`
- `feat/h100-semantic-evidence-foundation`
- `feat/mandatory-bug-hunting-gate`
- `feat/native-drawing-evidence`
- `feat/real-plan-space-rebuild`
- `feature/autocad-mcp-adapter-contract`
- `feature/h100-candidatefact-provenance`
- `feature/h100-dwg-semantic-evidence`
- `feature/h100-golden-integrity-cad-readonly`
- `feature/h100-level-elevation-semantics`
- `feature/h100-negative-evidence-hardening`
- `feature/h100-ug04-domain-status`
- `feature/h100-ug04-enforce-domain-truth`
- `feature/h100-ug06-adversarial`
- `research/h100-golden-understanding-lock`
- `verify/h100-golden-runner-cli`
- `verify/h100-golden-source-hashes`
- `verify/h100-ug03-cli-e2e`
- `verify/mainline-h100-checkpoint`

Do not delete the backup checkpoint `backup/2026-11-23-c58b2f0` or any branch not listed here without a fresh dependency check. Re-run the branch inventory and open-PR head/base scan immediately before deletion; never delete `main`, an active PR head/base, or a retained evidence branch.
