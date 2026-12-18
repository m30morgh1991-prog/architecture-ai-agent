## Live repository checkpoint — 2026-12-06 (verified against live GitHub)
- Full 2026-12-09 read-only audit of all 35 open PRs, branch dependencies, priority exact-head checks, stale stacks and safe continuation order: `docs/audits/OPEN_PR_AUDIT_2026-12-09.md`.

- **2026-12-09 scheduled health evidence:** Scheduled Governance Health Check run `48232271976` completed/success on event SHA `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b`. The job ran runtime smoke tests, the complete unittest suite (**510 tests passed**), and Bug Hunt governance contract tests (**10 tests passed**). This is read-only mainline health evidence; it does not replace exact-head PR gates, Golden DWG regression, Visual Runtime, or H100 acceptance, and it does not unlock H101.
- **Additional open-PR audit:** PR #184 (invalid detector confidence), #183 (offline heuristic invariant linter), #193 (architectural client brief requirements), and #191 (selected engineering workflow practices) each have PR CI Gate, Runtime Tests, and Mandatory Bug Hunt completed/success on their currently observed exact heads. They remain open; these checks are not merge approval. PR #183 remains an advisory heuristic only and is not wired into CI. PR #193 is a product-requirement document, not a runtime implementation.

- Current `main` HEAD: `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b` (documentation-only PR #182 merge). Latest code-bearing `main` SHA remains `9cc514598e35b34d4760e27fe6320e21e985970b` (PR #179).
- The repository default branch is `main`. Do not infer branch state from repository `pushed_at`; inspect exact refs and PR heads.
- **P0 security is NOT FIXED on main.** The mainline runtime still contains the plaintext all-interface listener described in the prior checkpoint. Do not deploy or describe mainline runtime as secure.
- PR #180: open, based on current main `c58b2f0b948b386ebe8b1efcc6f36b61b649ce6b`, exact head `109815f99005ba7024f0c80a5e48afae0499455a`. On this exact head, PR CI Gate, Runtime Tests, Mandatory Bug Hunt, CodeQL Python Analysis, Bandit and Dependency Audit, and AgentShield pilot were all observed completed/success on 2026-12-04. CodeQL workflow success/SARIF upload is not a zero-alert assertion. An internal adversarial COMMENT review was recorded on 2026-12-06 (review ID 6210396628); it is not independent human approval and not merge approval.
- The owner-approved alternative evidence path in `docs/security/LOCAL_HTTPS_SECURITY_REVIEW.md` is limited to loopback-only PRs #180 and #188. It permits documented internal adversarial review instead of claiming independent human review, but still requires exact-head automated checks, operational tests, residual-risk documentation, and explicit owner acceptance before any merge decision. Owner acceptance of the final residual risks remains PENDING.
- PR #188: open, stacked on `fix/security-https-runtime-current-main`, exact head `2081961799f907c19a81bf0ab8e629c810f81bdf`. Its PR CI Gate, Runtime Tests, Mandatory Bug Hunt, CodeQL Python Analysis, Bandit and Dependency Audit, and AgentShield pilot were observed completed/success on this exact head. Live HTTPS slow-client, trickle-client deadline, concurrency saturation/recovery, healthy-client responsiveness, certificate/hostname, authentication, plaintext rejection, and blocked-POST tests are present in its test suite and Bug Hunt evidence.
- PR #188 is **DIVERGED** from the latest PR #180 head: 11 commits ahead, 4 behind, merge base `8148b7f93d1c2e66e760ee3ac0177b3eeda7be1d`. The security-scan workflow file has identical content on both branches; the local security evidence document differs. Reconcile/rebase only after PR #180 is resolved; rerun all exact-head checks afterward. Do not retarget #188 to main prematurely.
- The #180/#188 internal adversarial reviews are COMMENT-only. Neither PR is approved or merged. No auto-merge, branch-protection change, bypass, or self-approval is authorized. The project owner must explicitly accept the documented residual risks and separately authorize merge actions.
- PR #189 and PRs #184–187 are outside the owner-approved alternative review scope; do not extend that exception to them.
- Security residuals remain: process-wide shared bearer token is not scoped authorization; token entropy/storage/rotation and certificate/key lifecycle require operator evidence; Origin/CSRF, rate limiting, remote/LAN access, Windows/AutoCAD host, and visual runtime remain NOT_RUN or out of scope. Remote/LAN and CAD writes remain DISABLED.
- H100 remains ACTIVE; H101 remains LOCKED. Golden DWG fixtures remain immutable. No PlanModel, ConstraintMap, ApprovedChangePlan, architectural understanding, or Golden DWG change is authorized by these security reviews.
- Immediate sequence: (1) owner reviews and explicitly accepts or rejects the documented local-only residual risks for #180/#188; (2) obtain separate explicit merge authorization, integrate #180 only under active rules and verify post-merge main CI; (3) reconcile #188 onto the resulting main and rerun exact-head CI/security/live tests; (4) obtain separate owner acceptance/merge authorization for #188; (5) only after P0 is resolved, resume H100 Golden Understanding. H101 stays locked until H100 acceptance evidence is complete.

---

## Historical checkpoint — 2026-11-21 (superseded by the live checkpoint above)

- Latest code-bearing `main` SHA: `9cc514598e35b34d4760e27fe6320e21e985970b` (PR #179 merge). The current `main` HEAD at this checkpoint is the documentation-only PR #181 merge `7d18c6acc6f3afccd16a8dea2b3fa14befe68895`; it changes only PROJECT_STATE.md, MASTER_HANDOFF.md, and Bug Hunt evidence, not runtime/product code. PR #178 was squash-merged at `e828d4e75b14bdb63c8f8be2fcc80856cd2966b3`.
- Post-merge checks on exact current main HEAD `7d18c6acc6f3afccd16a8dea2b3fa14befe68895`: PR CI Gate, Runtime Tests, and Mandatory Bug Hunt all completed/success. The code-bearing baseline `9cc514598e35b34d4760e27fe6320e21e985970b` also has all three post-merge checks completed/success.
- PR #178 integrated the 2026-11-19 and 2026-11-21 Shiraz/Fars regulatory research. The registry now contains 25 unique sources and 31 unique candidate rules; all rule source references resolve. New source IDs AR-SRC-022–025 hold M19 v5, M19 transition extension, M12 v5, and judgment 1405313900001131406. M24 source provenance and the 47/44 m versus 27/23 m conflict remain explicit and source-gated. No rule is executable and no compliance PASS was activated.
- PR #170 and #175 were closed as superseded by #178; their source identities were reconciled, not merged independently.
- PR #179 consolidated the 2D-first AI tool registry. Eight capability groups remain; Maket AI is a 2D test candidate, Maquete/3D work is excluded, and image-only/flattened-visualization services were removed from the active presentation shortlist. No tool was installed or functionally tested; this is a research roadmap only. PR #177 was closed as superseded.
- P0 security is NOT FIXED on main. Current `runtime/app.py` still binds plaintext HTTP to `0.0.0.0:8000`. Do not deploy or describe mainline runtime as secure until the corrective PR is merged and post-merge evidence is green.
- PR #180 is the current security remediation candidate, based directly on current main SHA `9cc514598e35b34d4760e27fe6320e21e985970b`, exact head `debe89501e1cb94162e29f8e784cb93aa32410c0`. PR CI Gate, Runtime Tests, and Mandatory Bug Hunt all completed/success on this exact head. It enforces HTTPS-only loopback TLS at 127.0.0.1:8443, TLS 1.2 minimum, authenticated read-only execution-record GET, and POST /v1/execute BLOCKED before body consumption. A COMMENT review was posted; independent security approval remains PENDING and is mandatory before merge. PR #176 was closed as superseded. No self-approval or bypass.
- Security residuals: runtime checks bearer-token length only (minimum 32 UTF-8 bytes); cryptographic randomness is operator-provisioned and must be protected/rotated. Scoped authorization, certificate/key lifecycle, Origin/CSRF, rate limits, timeouts, and secret-redaction require operational evidence. Remote/LAN and CAD execution remain disabled.
- PRs #171–174 and #150–154 are legacy/stacked runtime candidates; do not merge them independently ahead of #180. Reconcile/close as superseded only after the current security remediation is accepted.
- H100 remains ACTIVE. H101 remains LOCKED. PR #169 is stale against current main and cannot advance H101. PR #168 is draft and based on an older main; keep advisory-only and rebase/retest after P0.
- Legacy Autodesk/Golden PRs #127–132, CAD research PRs #149 and #155–158, regulatory research PR #119, and research PR #139 remain open for separate stale-base/evidence review. PR #130 remains dependent on #129. Do not merge from old-head checks.
- Golden DWG fixtures remain immutable: `test-assets/golden-projects/bagheri7.dwg` and `test-assets/golden-projects/afifiiiii.end.edit3.dwg`. No Golden file was modified by PRs #178/#179/#180. Real AutoCAD host/visual runtime remains NOT_RUN.
- Durable-state repair PR #181 merged at `7d18c6acc6f3afccd16a8dea2b3fa14befe68895`. This follow-up clarifies the distinction between the latest code-bearing SHA and the documentation-only checkpoint HEAD. Older historical records below are preserved as history and must not override this live section.

### Immediate continuation order
1. Obtain independent security review/approval for PR #180; do not merge before it.
2. After P0 acceptance, close or rebase superseded runtime stack PRs #171–174 and #150–154; verify post-merge main checks.
3. Refresh and triage stale Autodesk/Golden PRs #127–132, CAD PRs #149/#155–158, and regulatory PR #119. Preserve dependencies and exact-head CI gates.
4. Continue H100 Golden Understanding: entity semantics, OCS/WCS and INSERT transforms, door/window evidence, unit/scale, dimension-to-geometry association, and Persian text/font provenance. Unknowns remain UNKNOWN/NEEDS_REVIEW.
5. Keep H101 locked until H100 acceptance evidence is complete. No runtime editing or CAD write authorization from documentation work.

---

## Historical checkpoint — 2026-10-12 (superseded by the live checkpoint above)

- Latest verified main checkpoint is PR #125 merge commit `711c085508ab563d347c5c3918263317b08325f2` (PR #125 is merged). PR #121 merge commit `30e141bfb644d120e53c57070cd200df8fdbeeae` is a prior historical milestone, not the latest main checkpoint.
- PR #124 fixed a real Bug Hunt false-pass: headings/tokens inside fenced Markdown code previously could satisfy required evidence. The validator now ignores fenced blocks and fails closed on an unclosed fence. Regression coverage was added; post-merge checks on PR #124 merge commit `8cb2fe258f5dad3984f91492502630f4a6e28da6` were completed/success (PR CI #38164505118, Runtime #38164505129, Bug Hunt #38164505253).
- PR #125 is merged at `711c085508ab563d347c5c3918263317b08325f2`, persisting PR #124's verified state. This new checkpoint refresh corrects the stale top-level live checkpoint, which still pointed at PR #115 while later PR #124/#125 evidence had been appended lower in the files.
- Live PR checkpoint checked on 2026-10-13: PR #119 (Shiraz parking-rule/source audit), PR #126 (durable-state checkpoint repair), and PR #127 (clean mainline geometry-evidence replacement) are open. PR #121 was merged at `30e141bfb644d120e53c57070cd200df8fdbeeae`; PR #125 merge `711c085508ab563d347c5c3918263317b08325f2` remains the latest verified main checkpoint. PR #123 was re-opened by repository activity, then explicitly closed unmerged again on 2026-10-13 as superseded by PR #127. PR #127 current head `4a3642bc88314af58c56a628ce40c058fd8dd2a6` is based directly on main and all four exact-head workflows are completed/success: PR CI #38382657911, Runtime Tests #38382657906, Bug Hunt #38382657885, and read-only Golden DWG Evidence Export #38382658040. ECC found incomplete entity-specific geometry fields in `geometry.csv`; those fields are now exported, a regression test was added, and the review thread is resolved after all gates passed. `coordinate_frame_status=UNKNOWN` remains fail-closed until OCS/WCS semantics and INSERT transforms are reconciled. PR #127 remains unmerged pending required human approval. PR #126 exact-head gates all passed at `62d37e0a2fbf95c9ad7ad5db4c021ad54ec86f08`, but any new state-doc commit requires fresh exact-head checks. PR #119 remains research-only; verify the current official rule edition and applicability before any compliance claim.
- Durable-state rule: the top-level live checkpoint must name the latest verified main SHA, while historical H-stage notes must be explicitly labeled historical. Never infer latest state from appended sections alone.
- H100 remains active; H101 remains LOCKED until Golden Understanding acceptance evidence is green. Golden DWG fixtures remain immutable. No auto-merge, no bypass, no stage advancement from documentation work.

---

## Post-merge checkpoint — PR #124 / ECC-inspired TDD Bug Hunt validator hardening (2026-10-11)

- PR #124 was squash-merged into `main` as `8cb2fe258f5dad3984f91492502630f4a6e28da6`.
- The defect was reproduced during the test-only RED phase: required Markdown headings/tokens inside fenced code could be mistaken for valid Bug Hunt evidence.
- Minimal fix: validate exact heading lines and required tokens only outside fenced code blocks; an unclosed fence fails closed. Regression tests cover fenced-code headings and tokens.
- Post-merge required checks on the exact merge commit are completed/success:
  - PR CI Gate [#38164505118](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38164505118)
  - Runtime Tests [#38164505129](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38164505129)
  - Bug Hunt Gate [#38164505253](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38164505253)
- Scope was limited to Bug Hunt evidence validation and regression tests. No PlanModel, ConstraintMap, ApprovedChangePlan, BIM, architectural-understanding logic, runtime architecture editing, or Golden DWG assets were changed.
- H100 remains active; H101 remains LOCKED until Golden Understanding acceptance evidence is green. Golden DWG fixtures remain immutable.
- Next: create a separate documentation-only checkpoint PR to persist this verified state. Then pilot ECC Code Review independently, with concrete file/line and reproducible findings only. No full-toolkit installation, auto-merge, approval bypass, or autonomous H-stage advancement.

## Post-merge checkpoint — PR #120 / ECC workflow evaluation queued (2026-10-11)

- PR #120 merged to `main` as commit `8f6052e9f692a8247924c9b532ccb116c03be928`.
- Exact pre-merge head `22916262e0882164d904342af1be559d78f51c31` passed Bug Hunt Gate run [#38144467841](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144467841), PR CI Gate run [#38144467815](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144467815), and Runtime Tests run [#38144467813](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144467813).
- Post-merge mainline checks on exact commit `8f6052e9f692a8247924c9b532ccb116c03be928` are all completed/success:
  - PR CI Gate [#38144634836](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144634836)
  - Runtime Tests [#38144634842](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144634842)
  - Bug Hunt Gate [#38144634816](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38144634816)
- PR #120 adds a durable checkpoint for the already-merged ECC AgentShield pilot; it does not modify runtime logic.
- ECC TDD and Code Review remain research/pilot candidates, not installed or adopted. Next pilot must be isolated and evidence-based; no whole-toolkit install.
- H100 remains active; H101 remains LOCKED pending green Golden Understanding acceptance evidence. Golden DWG fixtures remain immutable.
- No auto-merge, approval bypass, or autonomous stage advancement.
## Post-merge checkpoint — PR #118 / ECC AgentShield pilot (2026-10-11)

- PR #118 was squash-merged into `main`; post-merge commit: `4c167caace10afe2806439f0f260bb544f95b7d0`.
- PR #117 was closed as superseded; no checks or protections were bypassed.
- Exact pre-merge PR #118 head `fb0a568336ca98aa7e468fdde2cdd41d7d91def7` passed required PR gates and the advisory AgentShield scan (Grade A, 100/100, zero findings).
- Post-merge mainline gates on exact commit `4c167caace10afe2806439f0f260bb544f95b7d0` are verified completed/success:
  - PR CI Gate run [#38143697507](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38143697507)
  - Runtime Tests run [#38143697485](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38143697485)
  - Bug Hunt Gate run [#38143697482](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38143697482)
- AgentShield is advisory only. Workflow success must not be interpreted as proof the scanner itself passed; it does not replace CI, Runtime Tests, or Bug Hunt.
- Scope is limited to coding-agent configuration scanning. No architecture understanding, PlanModel, ConstraintMap, Golden DWG, runtime-validation, or source-of-truth behavior changed.
- H100 remains active; H101 remains LOCKED until Golden Understanding acceptance evidence is genuinely green. Golden DWG files remain immutable.
- Next: pilot ECC TDD workflow and Code Review workflow independently on isolated changes; inspect outputs and licensing/security implications; adopt only useful coding-workflow helpers. No whole-toolkit installation, auto-merge, approval bypass, or autonomous H-stage advancement.
- This checkpoint was prepared only after all three post-merge gates completed successfully on the exact main SHA above.

# Project State

## Live repository checkpoint — 2026-10-11 (after PR #115)

- Verified latest main commit: `3b584b6459fadece28ed8744ca94ed7b0a01e5cf`, created by squash-merging PR #115.
- PR #115 exact pre-merge head `642671abab3dafa00c9ccd56037da1efc610aded` passed PR CI Gate #372, Runtime Tests #659, and Mandatory Bug Hunt #331 (completed/success) before merge.
- **Post-merge mainline Green is verified for `3b584b6459fadece28ed8744ca94ed7b0a01e5cf`:** PR CI Gate run #373, Runtime Tests run #660, and Bug Hunt Gate run #332 were all completed/success on this exact SHA. See [PR CI Gate #373](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38123425938), [Runtime Tests #660](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38123426028), and [Bug Hunt Gate #332](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38123426003).
- Scheduled Governance Health Check run #1 completed/success at [run #38095937202](https://github.com/m30morgh1991-prog/architecture-ai-agent/actions/runs/38095937202), running runtime smoke tests, the complete unittest suite, and Bug Hunt governance contract tests. It occurred before PR #115 merged (event SHA `caa8bdf5d74449ba70e52a699036bd5281a1967b`), so it confirms the scheduled workflow works but does not replace exact-SHA mainline gates.
- Ruleset `Min` (ID `24680937`) requires `runtime-tests`, `test`, and `Mandatory Bug Hunt`. Required approving reviews remain zero by the user's explicit decision; do not change this without explicit authorization.
- No secure AI execution provider has been configured or verified. The independent runner remains a deterministic policy contract, not a live AI execution service. No auto-merge or autonomous H-stage advancement is enabled.
- H100 remains active. H101 remains LOCKED until Golden Understanding acceptance evidence is genuinely green. Both Golden DWG files remain immutable.


## **H100 — Golden Understanding Gate — active on main**

**Current verified point:** PR #75 is merged to main at `c056c31ff97db532381c7466388200ff3cb62aeb`. Exact-head PR CI #219, Runtime #506, and Bug Hunt #176 were completed/success on PR #75. Mainline workflows for the merge commit are not exposed by the current PR-run query, so post-merge Green is not claimed.

### H100 historical input-source boundary verification
- PR: #66
- Branch: feat/h100-input-source-boundary
- PR head before merge: `2b0627c67e039db79749d67c000bc2bc2f84eeb4`
- Merge commit: `4f1363ead6c10378cbf807d29271ae315ae01c36`
- Exact PR-head Bug Hunt Gate #108: completed / success
- Exact PR-head PR CI Gate #151: completed / success
- Exact PR-head Runtime Tests #438: completed / success
- H100 PR Green Gate: satisfied for PR #66
- Post-merge main CI for merge commit `4f1363ead6c10378cbf807d29271ae315ae01c36`: not yet observed; therefore mainline Green Gate is NOT yet claimed.

### H100 implemented boundary
- Engineering Plan Input and Image Input are separate.
- Geometry evidence hierarchy: DWG/DXF → Vector PDF → Raster PDF → JPG/PNG/WEBP.
- Unknown PDF representation remains UNKNOWN / SOURCE_REQUIRED until inspection evidence exists.
- Source classification/provenance is carried through execution metadata.
- PlanModel + ConstraintMap + ApprovedChangePlan remain the only Source of Truth.
- Raster/image evidence cannot silently become authoritative geometry.

### Current H100 continuation after PR #75

- PR #73 persisted the real Golden DWG SHA-256 evidence from CI-checked-out bytes.
- PR #74 established the provider-neutral AutoCAD-MCP adapter boundary.
- PR #75 merged the persisted SHA-256 values, byte-level mismatch regression, stronger Bug Hunt evidence contract, and a dependency-free read-only CAD inspection adapter.
- Golden SHA-256: `bagheri7.dwg = 865244d69e260d9ad23abed7b3ecaeb4df8b5f7da562c8d0284b466f3da13e6a`.
- Golden SHA-256: `afifiiiii.end.edit3.dwg = 508673cf44661b8b46fbb7f98992fffc99bd7d87531c1011fc5b8139d65a11a5`.
- Both preserved Golden DWGs remain fail-closed for uncertain structural semantics; hashes establish source identity, not semantic truth.
- AutoCAD-MCP remains read-only/adapter-only; no live AutoCAD write is enabled.
- Bug Hunt now requires affected contracts, risk classification, negative tests, and unresolved-findings evidence in addition to reproduction/root-cause/regression/fail-closed/exact-head evidence.

## H100 continuation
PR #66 established the source boundary; PR #68 established semantic/drawing evidence; PR #69 locked Golden Understanding research; PR #70 is the active Golden Understanding Regression implementation; PR #72 adds the standalone CLI E2E verification.
Do not start H101 until UG-01..UG-09 are Green and the verified state is persisted.

Current active sequence:
1. PR #71 standalone Golden Understanding runner is merged at `671133d4ab8941b2a38c79597769d8df2b18269e`; exact-head pre-merge gates were green.
2. PR #72 standalone Golden runner CLI E2E is merged at `b55242becb786fb4f932c671cf98e61c5aa3686d`; exact-head PR CI #204, Bug Hunt #161, and Runtime #491 were green.
3. PR #75 is merged at `c056c31ff97db532381c7466388200ff3cb62aeb`; exact-head gates were green.
4. Golden source SHA-256 values are now persisted and byte-verified by regression.
5. Read-only CAD inspection adapter is implemented behind the provider-neutral contract; live AutoCAD remains blocked.
6. UG-04/UG-06 and full Golden semantic ground truth remain pending; H101 stays locked.
3. Keep dimensions, levels, view markers and vertical circulation UNKNOWN unless source evidence supports them.
4. Apply reconciliation/provenance/fail-closed checks before authoritative PlanModel promotion.
5. Run exact-head REAL CI + Runtime + Bug Hunt + required regression.
6. Persist only verified state, then unlock H101.

## Integrated research checkpoint — 2026-10-08

### Newly consolidated decisions
- External architecture-agent research is part of the project knowledge layer; it does not create a second semantic graph.
- Useful patterns include scene graph/relations, raster-to-wall/opening reconstruction with uncertainty, semantic intent → deterministic geometry, knowledge/skills + feedback, and CV → CAD/BIM/IFC bridging.
- YQArch/AutoCAD is a future Execution Adapter capability, not the project brain.
- No arbitrary LISP path and no direct LLM → AutoCAD geometry authority.
- Iranian architectural drawing language is a first-class semantic evidence layer.
- Level/stair/section inferences remain fail-closed and require explicit consistent evidence.
- Standards and knowledge sources feed traceable Rule/Validation layers.
- Core invariant: **understand the plan before generating or editing the plan**.

### H100 continuation priorities
1. Bind evidence IDs/provenance to semantic facts.
2. Wire contradiction/missing-evidence handling and fail-closed propagation.
3. Complete drawing semantics/dimensions/annotations/markers/scale/unit coverage.
4. Integrate architectural relations into the canonical PlanModel/ConstraintMap.
5. Apply Golden DWG regression where applicable.
6. Run exact-head REAL CI + Bug Hunt + required regression; persist only verified state.
7. Continue to H101 only after Green Gate.

## Durable governance

- Required cycle: Implement → REAL CI → Verify → Regression → Persist State → Continue.
- Green Gate requires exact-head real CI completed/success plus required verification/regression evidence.
- queued/in_progress/cancelled/failure/missing/unobserved is never GREEN.
- Bug Hunting is mandatory after red tests.
- Notion is excluded from governance.
- Golden DWG assets remain preserved.
- “بکاپ بگیر” means additive checkpoint; never destructive reset.


### H100 mainline checkpoint — PR #76
- PR #76 merged at `8880b1890d5094771662464b48a294c9563a3059`.
- Exact-head PR #76: PR CI #225 SUCCESS, Runtime #512 SUCCESS, Bug Hunt #182 SUCCESS.
- Added executable mainline checkpoint coverage for Golden source binding, UNKNOWN status, fail-closed state documentation, and read-only CAD boundary.
- Mainline post-merge workflow Green is still not claimed because the current workflow-run query exposes PR-triggered runs only.


### H100 UG-04 checkpoint — PR #78
- PR #78 merged at `79790fce10ec89b64dfbe613e5dbb1b321eadb76`.
- Exact-head PR CI #229, Runtime #516, Bug Hunt #186 = SUCCESS.
- Every required Golden semantic domain now has explicit machine-readable `expected_domain_status`; current truth is explicitly UNKNOWN.
- UG-04 is implementation-complete; semantic truth remains unresolved and fail-closed.


### H100 UG-06 checkpoint — PR #80
- PR #80 merged at `d0f40f2fac5f1df20c3bbfbd96eaeab966002e03`.
- Exact-head PR CI #233, Runtime #520, Bug Hunt #190 = SUCCESS.
- A machine-checkable adversarial manifest now covers every current fail-closed category with explicit non-PASS expected decisions.
- These are contract-level adversarial fixtures; real-world image/DWG adversarial fixtures remain a follow-up and H101 remains locked.


## H100 mainline checkpoint — PR #82

PR #82 merged at `a08750765c19aadce02003e6fa221532d073992f`. Exact-head `3ea24d659490c7f809bb8579b3ea1e3efbe627fb` had PR CI #244 SUCCESS, Runtime #531 SUCCESS, Bug Hunt #201 SUCCESS. The PR closed the evaluator gap so `expected_domain_status` is actually consumed; current Golden semantic truth remains explicitly UNKNOWN, so this does not claim semantic understanding. Post-merge workflow runs for the merge commit are not exposed by the current workflow-run query; therefore mainline post-merge Green is not claimed.

### Next H100 priority
- Build actual semantic Golden truth from read-only DWG/CAD evidence, not guessed labels or VLM-only interpretation.
- Expand contract-level adversarial fixtures into real-world transformed/defective drawing fixtures.
- Keep H101 locked until the remaining Golden Understanding gates have real evidence.

### H100 PR #83 checkpoint — read-only DWG semantic evidence
- PR #83 merged to main at `d92eb9d3f63819e744b1c901504d447508cd9cab`.
- Exact PR head `ce3a2298495f579f37b51c17961d03dbd467f4d8`: PR CI #252 SUCCESS, Runtime #539 SUCCESS, Bug Hunt #209 SUCCESS.
- Added conservative `ezdwg` read-only semantic evidence extraction for the preserved Golden DWGs.
- Evidence includes source identity, entity/layer/block evidence, text, dimensions, and only explicit direct semantic candidates. Generic geometry is not promoted to architectural truth.
- Semantic authority remains false; unsupported semantic domains remain UNKNOWN/fail-closed.
- Post-merge workflow query for merge commit returned no exposed runs, so post-merge Green is NOT claimed.
- Next priority: reconcile extracted CAD evidence into provenance-bound semantic facts and build real-world adversarial Golden fixtures before unlocking H101.


### H100 PR #84 checkpoint — DWG evidence reconciliation bridge
- PR #84 merged to main at `2038ea392fcaeccafc67f8d5ea695a16ff34a918` after repaired exact head `bd86bb20141fba44cc25c1c93aee44b00645125d` passed PR CI #258, Runtime #545, and Bug Hunt #215.
- The bridge normalizes source-bound read-only DWG candidates, text, and dimensions into the existing `DrawingEvidence` contract; it does not create a second PlanModel and ignores generic geometry as architectural truth.
- The first Bug Hunt failure was a governance-format defect in `PR-84.md`; the exact required headings were restored and all three REAL CI gates then passed at the repaired exact head.
- Semantic Golden truth remains unresolved. Real-world adversarial DWG/image fixtures remain pending. H101 remains locked.
- Post-merge workflow query for merge commit `2038ea392fcaeccafc67f8d5ea695a16ff34a918` returned no exposed runs; therefore post-merge Green is NOT claimed.
- Next priority: bind reconciled evidence to CandidateFacts/provenance, add contradiction/negative-evidence checks, then build real-world adversarial Golden fixtures before any H101 unlock.


### H100 PR #86 checkpoint — CandidateFact provenance

- PR #86 merged to `main` at `117e6f52cbe02bedc59dfbf73810a821d7a70765`.
- Exact fixed PR head `e9804928523e0f3ed3b6c8a9847fbc400247ab32` passed PR CI #264, Runtime #551, and Bug Hunt #221.
- PR #86 binds source-bound DWG evidence to deterministic CandidateFacts and validates evidence-reference/source-SHA continuity; contradiction handling is preserved rather than silently discarded.
- The first Bug Hunt failure was governance-only (`## Bug Hunt` heading missing); it was fixed and re-run successfully at the exact fixed head.
- Current main post-merge workflow query returns no runs for the merge SHA, so post-merge Green is NOT claimed.
- Open PRs: none at checkpoint time.
- H100 remains active; H101 remains locked.

### Immediate next H100 execution
1. Strengthen contradiction and negative-evidence handling at the DWG evidence boundary.
2. Add conservative level/elevation, section marker/cut-plane/direction, scale/unit, and Iranian drawing-language semantics.
3. Expand contract-level adversarial coverage into real-world transformed/defective Golden fixtures.
4. Run exact-head PR CI + Runtime + Bug Hunt + required Golden regression.
5. Persist only verified state; do not unlock H101 without Green Gate evidence.



### H100 PR #88 checkpoint — negative evidence hardening

- PR #88 merged at `a6ae2d3273dc97face2fbb3e3190dd7a333f7bdb`.
- Exact verified PR head `b465b5951c27f1df4164ef02adf854d14f4dd15a`: PR CI #269 SUCCESS, Runtime #556 SUCCESS, Bug Hunt #226 SUCCESS.
- PR #88 hardens contradiction/required-evidence references to the same source-bound DrawingEvidenceSet and rejects missing/cross-source references plus support/contradiction overlap.
- PR #88 first exact-head attempt failed because an existing contradiction test used an unbound fixture; the fixture was repaired with independent source-bound evidence and all gates passed.
- PR #87 checkpoint merged at `e520aaf91063cb45a424b76a1960b804b9b56852`; its final exact head `719ae231390e3cdbbe66de0230cdceb1d058b547` passed PR CI #270, Runtime #557, Bug Hunt #227.
- Post-merge workflow query for PR #88 merge SHA currently exposes no runs; post-merge Green is NOT claimed.
- H101 remains locked.

### Next H100 execution
1. Add conservative level/elevation semantics.
2. Add section-marker/cut-plane/direction semantics.
3. Add scale/unit semantics.
4. Integrate Iranian drawing-language conventions without promoting unsupported raster/vector inference.
5. Build real-world transformed/defective Golden fixtures and evaluate fail-closed decisions.


### H100 PR #90 checkpoint — level/elevation evidence

- PR #90 merged at `c4011e0a8b67b3da41b755dfb485c1f2b60a71a0`.
- Exact head `5ab500c72151e64f8a63c80c211c3d5522ed7cb3`: PR CI #276, Runtime #563, Bug Hunt #233 all SUCCESS.
- Added conservative direct DWG level/elevation evidence extraction. Explicit level context/unit is supported; arbitrary numeric text remains UNKNOWN.
- No floor relation or stair-count inference is promoted yet.
- H101 remains locked.
- Post-merge workflow runs for `c4011e0...` are not claimed until exposed.

Next: section marker/cut-plane/direction semantics, then scale/unit semantics.


## H100 PR #91 checkpoint — persisted after PR #90

- PR #91 merged to main at \`2dfcd893ed97028f69982477dc7d9d6741eff9ca\`.
- Exact PR #91 head \`1d6eb08b16abaf60b2c2bd5ed390db962c38b864\`: PR CI #287, Runtime #574, Bug Hunt #244 = SUCCESS.
- This is a documentation/state checkpoint only; it does not claim new runtime semantics or post-merge mainline Green.
- H100 remains active and H101 remains locked.

## H100 PR #93 — section-marker evidence implementation in progress

- Branch: \`feature/h100-section-marker-semantics\`.
- Adds conservative read-only DWG evidence for explicitly contextualized section/cut-plane/elevation/detail markers and explicitly named marker blocks.
- Marker evidence is bound to source SHA-256 and DIRECT provenance.
- Bare labels such as \`A-A\` remain unpromoted without context.
- Direction and cut-plane geometry remain UNKNOWN even when marker presence is supported; arrow glyphs do not establish direction.
- Exact-head PR CI, Runtime Tests, Bug Hunt, and required Golden regression are pending verification. This branch is NOT Green until all required gates are completed/success.


## Research checkpoint — architectural books evidence map (clean branch, 2026-10-09)

- Added `docs/research/architectural-books-evidence-map.md` from the cleaned research content on an isolated branch created directly from `main`.
- This checkpoint contains architecture-only source mapping: Iranian drawing vocabulary; dimension/scale evidence; plan-section-elevation-roof-detail relations; phase-2 completeness; stair/level evidence; cross-view coordination; traceability; ambiguity and missing-evidence tests.
- The two 31-page phase-2 references are retained separately until page-image/content comparison proves duplication.
- This is initial text/index research, not a full visual audit or implementation claim. No runtime code or acceptance criteria changed.
- H100 remains active; H101 remains locked. Exact-head PR CI, Runtime Tests, and Bug Hunt must all pass before merge.


## H100 research checkpoint — educational drawing references (mainline refresh, 2026-10-09)

- Prepared from current main commit `5aa7b31c446a0aacbbc49fdc0b40e08390768f97`, preserving the merged PR #96 architectural-books evidence map.
- Carries forward the educational drawing-reading reference summary, candidate comparison, Jorjani candidate record, and Architecture Understanding Core documentation integration.
- Candidate catalog entries remain `CATALOG-VERIFIED / NOT YET STUDIED` until the actual legal edition is inspected. Educational references do not override current official regulations; uncertain claims remain source-required/review-only.
- Documentation-only scope: no runtime code, PlanModel, ConstraintMap, ApprovedChangePlan, or Golden DWG assets are modified by this checkpoint.
- Exact-head PR CI, Runtime Tests, Mandatory Bug Hunt, and any applicable regression gates are required before merge. No Green claim is made until those checks complete successfully.
- H100 remains active; H101 remains locked.


## H100 integration checkpoint — scale/unit fail-closed contract queued after PR #101 (2026-10-09)

- PR #101 merged into main at `e6b0283551b75862787376f9a5d8a54d17f80c87`; educational drawing-reference documentation and the PR-specific Bug Hunt record are now on main.
- PR #98 scale/unit fail-closed changes are being refreshed onto this exact mainline in a clean integration branch. This contract is a prerequisite for PR #99's DWG metadata bridge.
- Intended safety invariant: unknown, unsupported, malformed, or conflicting unit evidence cannot become PASS. Native unit declaration alone does not prove scale or dimension-to-geometry correspondence.
- This integration changes runtime code and tests; it is not documentation-only. Exact-head PR CI, Runtime Tests, Mandatory Bug Hunt, and applicable Golden regression must complete successfully before merge.
- Golden DWG inputs remain immutable. H100 active; H101 locked.


## Plan-understanding research checkpoint — 2026-10-10

- Research record: `docs/research/plan-understanding-research-and-revit-ai-review-2026-10-10.md`; capability mapping: `docs/research/ARCHITECTURE_AGENT_FEATURE_FILE_MATRIX.md`.
- Highest-value additions are evaluation patterns from fpvec-lab/ResPlan-FP (separate wall/room/opening metrics, topology, correction cost), AEC-Geometric-Bench (external geometric validation subject to non-commercial data terms), and ConstructDrawingAI CIR (vector-first ingestion, explicit connectivity, provenance/confidence, perception/reasoning separation).
- Raster-to-Graph, FloorPlan2IFC, FloorPlanCAD, and PerDAW are recorded as follow-up research candidates; their dependencies, dataset access, and artifact-specific licenses must be reviewed before use.
- Revit product review distinguishes Drafted in Revit (new schematic single-storey house-plan generator) from WiseBIM AI (existing 2D plan-to-Revit reconstruction) and Autodesk Assistant/Generative Design (model/documentation actions and constrained alternatives). None proves Iranian code compliance or the project's required understanding of levels, stairs, section direction, and local drafting language.
- No external code or dataset was imported. No new runtime provider/dependency was added. The research record does not change the Source of Truth or authorize a parallel semantic model.
- Licensing guardrail: AEC-Geometric-Bench data and FloorPlanCAD material have non-commercial restrictions described by their maintainers; ConstructDrawingAI code is PolyForm Noncommercial. Verify each artifact's terms before reuse.
- Acceptance remains fail-closed: external scores do not replace source-bound Golden semantic ground truth. Golden DWGs are immutable. H100 remains active and H101 remains locked until actual semantic acceptance evidence and all exact-head gates are green.


## Post-merge checkpoint — PR #113 and independent runner (2026-10-10)

- PR #113 (plan-understanding research and Revit AI review) was merged using squash at `caa8bdf5d74449ba70e52a699036bd5281a1967b`. Research findings and file mappings are now on main; no external code, packages, or datasets were imported.
- Exact PR-head `36e73894c43b96ff4454b8367e7c182dd4c40307`: PR CI Gate run #363, Runtime Tests run #650, and Mandatory Bug Hunt run #322 all completed/success. These are PR-head results, not post-merge mainline verification.
- Post-merge mainline workflow evidence for `caa8bdf5d74449ba70e52a699036bd5281a1967b` has not been observed through the available workflow query. Mainline Green is therefore NOT claimed.
- Independent runner remains design + deterministic fail-closed policy only. The scheduled read-only health-check workflow exists, but its first successful post-merge manual/scheduled run is not yet verified. No AI execution provider or credentials are configured/verified; autonomous editing remains disabled.
- Next non-conflicting steps: verify a health-check run from GitHub Actions; research/select an allowed provider/execution backend without committing secrets; then implement a bounded, event-driven canary in an isolated branch with strict concurrency, budgets, exact-SHA checks, and failure recovery.
- H100 remains active and H101 locked. Golden DWGs remain immutable. Human-controlled merge and stage advancement remain mandatory.

## Live cleanup checkpoint — 2026-12-18

- Live branch inventory: 191 refs (two pages; no third page).
- Open PR queue reduced from 35 to 23 by closing #119, #139, #149, #150, #151, #152, #154, #171, #172, #174, #190, and #192 as historical, superseded, or not planned. Disposition comments were recorded on each.
- The 12 corresponding branch refs were retained. No branch deletion, merge, force-push, or H-stage advancement occurred.
- Current open PRs: #195, #188, #180, #187, #186, #185, #189, #193, #191, #184, #183, #169, #173, #168, #158, #157, #156, #155, #129, #127, #128, #130, #132.
- Security and Golden evidence dependency chains remain open and must be reconciled in order. Mainline P0 security remains NOT FIXED; H100 remains ACTIVE and H101 LOCKED.
- Full refreshed disposition and exact-head evidence: `docs/audits/OPEN_PR_AUDIT_2026-12-09.md` (live refresh section dated 2026-12-18).
- This documentation refresh changes no runtime behavior and is not merge authorization.


## Product requirement reconciliation — PR #193 absorbed into durable checkpoint (2026-12-18)

- PR #193 adds the accepted Architectural Client Brief & Requirements Analysis requirement. Its complete specification is preserved at `docs/architecture/architectural-client-brief-requirements-analysis.md`.
- The requirement workflow is Client Intake → Architectural Analysis → Designer Brief → Approved Architectural Design Brief, upstream of PlanModel and ConstraintMap.
- Client-facing and designer-facing questions remain separate. Requirements retain IDs, provenance, certainty/status, dependencies, approvals and version history. Missing or contradictory evidence remains UNKNOWN / SOURCE_REQUIRED / NEEDS_REVIEW / BLOCKED; assumptions are not silently promoted.
- This is a product requirement only. No runtime questionnaire, PlanModel/ConstraintMap schema change, BIM capability, regulatory automation, CAD editing, or render-generation implementation is claimed.
- PR #193 and PR #195 both touched durable state files. Their changes are reconciled here without replacing the 2026-12-18 cleanup/security checkpoint or dropping the new requirements specification. PR #193 remains open pending verification of this consolidated checkpoint; no merge or close action is implied.


## Live repository follow-up — 2026-12-18 (conflict dispositions and branch deletion audit)

- Open PR count is now 21 (down from 35): 14 PRs are closed unmerged with recorded dispositions: #119, #139, #149, #150, #151, #152, #154, #171, #172, #174, #190, #192, #127, and #193. No PR was merged in this cleanup.
- PR #193's complete Architectural Client Brief & Requirements Analysis specification was copied into this branch and the state/handoff deltas were reconciled. Consolidated exact head `363cedba030f8db126967a3e79bf61619cbe9abf` passed Runtime Tests, PR CI Gate, and Bug Hunt Gate. PR #193 was then closed unmerged as superseded.
- PR #127 was compared file-by-file with #129 and closed unmerged as superseded. #129 contains the entity-specific geometry export and CSV regression coverage, plus stricter boolean/degree validation and additional scale/unit/layer evidence. #129 remains the canonical Golden candidate, not yet merge-ready.
- Golden dependency chain: #129 → #130 → #132. #130 is still based on the older #129 SHA `4924622886aa00d7f1c039e010269b7d47f7c359`, is 3 commits ahead / 29 behind current #129 and is currently non-mergeable. Reconcile #129 first, then rebase/retest #130, then #132.
- Security dependency: #180 exact head `109815f99005ba7024f0c80a5e48afae0499455a` has PR CI, Runtime, Bug Hunt, security scans and AgentShield pilot completed/success. #188 is 11 ahead / 4 behind #180 (merge base `8148b7f93d1c2e66e760ee3ac0177b3eeda7be1d`) and has its own exact-head checks completed/success. Reconcile #188 only after #180 is resolved; rerun exact-head and live resource-exhaustion tests after rebase. Owner residual-risk acceptance and separate merge authorization remain pending.
- The 44 branch deletion candidates were revalidated: all 44 refs still exist and none is the head of a current open PR. The connected GitHub toolset exposes branch listing and ref update but no branch/ref deletion action; therefore no deletion was executed. Do not treat candidate identification as deletion.
- Total branch refs remain 191. The 44 deletion candidates and the closed-PR refs remain retained until a repository-authorized deletion mechanism is available and dependency checks are repeated.
- Remaining open PRs (21): #195, #191, #189, #188, #187, #186, #185, #184, #183, #180, #173, #169, #168, #158, #157, #156, #155, #132, #130, #129, #128.
- H100 remains ACTIVE; H101 remains LOCKED. Golden DWG fixtures remain immutable. Mainline P0 remains NOT FIXED until #180 integration and post-merge exact-SHA verification.
