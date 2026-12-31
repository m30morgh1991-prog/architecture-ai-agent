# ADR-001: Treat HTTPS as a transport and deployment concern, not an MVP development blocker

- **Status:** Accepted (project-owner direction; repository PR review and CI remain required)
- **Date:** 2026-12-31
- **Scope:** Architecture AI Agent MVP development and service-boundary design
- **Decision owner:** Project owner

## Context

Recent project work has allowed HTTPS hardening and security review to dominate the critical path while the core architectural workflow is not yet delivering its intended end-to-end value. The product's primary objective remains: ingest a plan, understand it with explicit evidence and uncertainty, analyze constraints and impacts, propose controlled changes, and validate the result.

HTTPS is a transport mechanism. It should not define the domain model, module contracts, or the order in which the core product capabilities are developed. At the same time, the current mainline runtime is documented as exposing a plaintext listener on `0.0.0.0:8000`; therefore this decision does not declare the runtime safe to deploy or expose.

## Decision

1. **Remove HTTPS hardening from the core MVP development critical path.** Core domain logic, PlanModel, ConstraintMap, evidence handling, impact analysis, rules, proposals, validation, and audit work may proceed independently of completing the HTTPS security lane.
2. **Keep transport independent from domain contracts.** Inter-module communication must be defined through stable, versioned interfaces/contracts. HTTP/TLS is an adapter/transport choice at service boundaries, not part of domain semantics.
3. **Use HTTPS where network transport is actually required.** Any enabled network-facing service boundary must use HTTPS/TLS with certificate validation and appropriate authentication. Do not add HTTPS complexity to in-process calls or isolated unit tests where no network transport exists.
4. **Preserve a strict deployment gate.** Until the existing P0 listener issue is remediated and verified on the exact integrated main SHA, do not deploy, expose, or describe the mainline runtime as secure. No plaintext listener exposure, remote/LAN/public access, or browser exposure is authorized.
5. **Keep execution disabled.** `POST /v1/execute`, CAD/DWG writes, remote execution, and any path bypassing PlanModel → ConstraintMap → ApprovedChangePlan → validation remain BLOCKED/DISABLED.
6. **Run security work as a bounded parallel lane.** PR #180 (HTTPS-only loopback runtime) and dependent PR #188 (bounded concurrency/timeouts) remain security/deployment remediation candidates. They are not a prerequisite for continuing isolated core development, but they remain prerequisites for enabling the affected network runtime. Their existing review, residual-risk acceptance, exact-head CI, operational-test, and separate merge-authorization requirements remain unchanged.

## Consequences

### Positive
- Core architectural capability work can progress without waiting for transport hardening.
- Domain contracts remain portable across in-process, local, and future network transports.
- Security remediation retains a clear, enforceable deployment boundary instead of being discarded.

### Negative / risks
- The mainline runtime remains unsuitable for deployment until the P0 issue is resolved.
- Any work requiring a live network service must use a verified safe environment or remain blocked.
- Module interfaces must be designed carefully so transport-specific details do not leak into domain logic.

## Required implementation rules

- Prefer direct in-process interfaces for modules within one process; use an explicit adapter only where a real process/service boundary exists.
- Tests that do not require networking should not require certificates, ports, or TLS setup.
- Integration tests for an enabled network boundary must exercise TLS verification, authentication, failure behavior, and the relevant operational limits.
- Keep UNKNOWN / SOURCE_REQUIRED / NEEDS_REVIEW / ABSTAIN / BLOCKED semantics fail-closed. This ADR does not weaken validation or approval rules.
- A successful documentation PR or CI run does not establish runtime security, product acceptance, H100 completion, or permission to merge the security PRs.

## Follow-up

1. Record this ADR through the normal documentation PR and verify its exact-head CI.
2. Reorder the active MVP backlog around the core plan-understanding and controlled-change workflow; keep #180/#188 in a separate security/deployment lane.
3. Resume core work using isolated/local tests that do not expose the current mainline listener.
4. Revisit the deployment gate only after #180/#188 evidence, owner residual-risk acceptance, separate merge authorization, and post-merge exact-main verification are complete.

## Explicit non-goals

- This ADR does not remove HTTPS/TLS requirements from network services.
- It does not authorize disabling existing security controls, exposing the current plaintext listener, or accepting security residual risks.
- It does not authorize merging or closing any PR, changing branch protections, enabling remote/LAN access, or enabling CAD execution.
