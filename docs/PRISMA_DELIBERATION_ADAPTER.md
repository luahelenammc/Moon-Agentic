<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Deliberation–Execution Bridge (DEB)

Optional adapter for PRISMA-owned [deliberation-receipt/1](https://github.com/luahelenammc/PRISMA/blob/main/docs/DELIBERATION_RECEIPT.md). Initial contract implementation review: [PRISMA #5](https://github.com/luahelenammc/PRISMA/pull/5), candidate commit 31cba376c8c8756abeb87b365ea742e3038b28da. A review branch is not accepted release authority. Do not activate the dependency until the compatible contract is read back from the accepted peer. Standalone Moon Agentic and standalone PRISMA remain usable.

## Mapping
PRISMA owns deliberation semantics, evidence labels, role questions, disagreements and candidate work. Moon Agentic owns collective composition and the adapter. Source owns the mission envelope, source revision, registry and mutation gates. AOP owns routing, grants and execution acceptance discipline. No schema ownership moves. Use the current Source envelope and existing return bus rather than creating a competing transport.

1. Resolve the PRISMA receipt version, source revision, receipt reference and current authority; inspect the candidate work and stop reason. A simulated receipt can propose work but cannot certify any action. An unresolved decision can be considered for bounded research, never presumed approved.
2. Root reviews the selected work unit and explicitly obtains the separate mandate, authorization, acceptance criteria and current source. No eligible work or no delta means no dispatch; incompatible or missing peer holds dependent action only.
3. Bind round_id, revision, work_id and receipt_ref as adapter-side correlation metadata. Do not invent fields on the sovereign envelope; use an allowed reference or sidecar owned by the originating workspace. Map authorized work to existing mission IDs, registry, transport and optional grant under Source/AOP gates. Never infer permission from receipt validity.
4. Choose actual eligible agents with adaptive formation and AOP admission. Report unresolved capability or required independence rather than silently substituting simulation. Use actual transport and idempotency. No side effect on replay; changed candidate needs supersession and revalidation.
5. Return correlated evidence, disposition, actual realization, source revisions, blockers, rejected claims, readback references and resource reconciliation reference through the existing bus. Return is not acceptance; only the originating root can accept after independent verification.
6. PRISMA may reopen only affected claims, preserve dissent and update its candidate analysis. Any subsequent action requires a new authorized mission. Source owner decides durable writeback.

The local deterministic adapter gate checks minimal metadata only and never returns an authorization. It does not import or execute peer code. See synthetic fixture and tests; this is not a working provider integration.
