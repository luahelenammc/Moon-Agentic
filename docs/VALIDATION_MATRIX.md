<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Federation validation matrix

This matrix records the evidence available for the Moon Source implementation branch. PASS means the listed bounded check ran and passed; it does not imply a hosted runtime, provider behavior, live cross-repository transport, or economic outcome. Unrun host-dependent work remains explicit.

| ID | Status | Evidence and boundary |
|---|---|---|
| T01 | PASS | Existing Agentic Continuity remains the standalone contract; the old synthetic checkpoint validator passed. No new fields are mandatory for a single run. |
| T02 | PASS | Existing AC 1.1 sample checkpoint passed validate_agentic_checkpoint.py; the 1.1 bootstrap path remains and the extension is additive. |
| T03 | PASS | Manifest fallback and standalone boundaries are checked locally; the AOP-dependent step is marked PARTIAL/PEER_UNAVAILABLE. |
| T04 | PASS | Published manifests and three schema bodies read back at the merged release commits; reciprocal identities, versions, ownership and SHA-256 pins match. See the [compatibility receipt](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/agentic/COMPATIBILITY_RECEIPT.md). |
| T05 | PASS | Synthetic READY/manual packet validates and documentation distinguishes READY, ACK, RETURNED, and acceptance. No dispatch was performed. |
| T06 | PASS | Regression test detects a repeated message ID in a synthetic packet list; no real side effect or provider ledger was exercised. |
| T07 | NOT_RUN | Connector-failure rerouting is specified, but no real connector or authorized fallback route was exercised. |
| T08 | NOT_RUN | No source write occurred; conflict preservation/readback requires an authorized mutable source. |
| T09 | NOT_RUN | DEFRAG/backlog distinction is documented; no live work inventory or cursor was exercised. |
| T10 | NOT_APPLICABLE | Numerical pool admission is AOP-owned; Source holds only a read-only reference. |
| T11 | NOT_APPLICABLE | CAS/cooperative economic ledger behavior is AOP-owned and not implemented in Source. |
| T12 | NOT_APPLICABLE | In-flight grant liability is reconciled by the AOP ledger owner. |
| T13 | NOT_APPLICABLE | Cycle and writer-epoch transitions are AOP economic governance. |
| T14 | NOT_APPLICABLE | Forecast and consumption reconciliation are AOP economic governance. |
| T15 | NOT_APPLICABLE | Utilization regime and grant sizing are AOP economic governance. |
| T16 | NOT_APPLICABLE | Economic idle/hold decisions belong to AOP; Source does not create demand or grants. |
| T17 | NOT_APPLICABLE | Harvest window and reset crossing are AOP economic governance. |
| T18 | NOT_APPLICABLE | Human reserve and conservation precedence are AOP economic governance. |
| T19 | NOT_APPLICABLE | Cost telemetry and pilot envelope are AOP economic governance. |
| T20 | PASS | Synthetic registry test keeps routine lifecycle state separate from work state; rollout documentation explicitly preserves a paused agent's pause. |
| T21 | NOT_RUN | Partial rollout and per-agent rollback are specified but no live multi-agent configuration was changed. |
| T22 | PASS | Claim ceiling and rollout method distinguish installation from unverified effectiveness; no savings/effectiveness claim is made. |
| T23 | NOT_RUN | Aggregator handles missing/stale states by method; no recipient delivery or deduplication service was exercised. |
| T24 | PASS | Registry and manifest contain no grant-writer authority; economic import is explicitly read-only. No grant was emitted. |
| T25 | PASS | New federation artifacts use synthetic references; scan found no private Drive URL, account ID, bot identifier, quota, or personal runtime configuration. |
| T26 | PASS | Agentic Continuity canonical-only ZIP plus three skill archives that embed the updated Responsibility Map were rebuilt and checked for deterministic bytes, source hashes, license, archive structure, and local links; unrelated packages were not regenerated. |
| T27 | PARTIAL | Staged offline validation passed before publication; the published release pair was confirmed by read-only GitHub retrieval. Live peer failure/incompatibility was not separately executed. |
| T28 | PASS | Only Moon Source is the target. No PRISMA/Cortex edit, new repository, hosted service, external routine, or private-runtime write was made. |

## Checks executed

- python scripts/validate_agentic_checkpoint.py — PASS: existing AC synthetic checkpoint and rejection probes.
- python scripts/validate_agentic_federation.py --check — PASS: local manifests, schema digests, and synthetic fixtures.
- python scripts/test_agentic_federation.py — PASS: 5 regression tests.
- python scripts/check_readme_translations.py — PASS: source SHA and four translations synchronized.
- python scripts/build_public_skills.py --check — PASS for Agentic Continuity and the three public skill bundles that embed the changed Responsibility Map; a base-snapshot run also passed before that dependency closure was rebuilt.
- python scripts/test_public_skill_packages.py — PASS for Agentic Continuity and the three affected public skill bundles; unrelated skill packages were left unchanged.
- Python compilation of the changed federation scripts and maintenance entrypoint — PASS.

The full source validation workflow passed on the merged candidate; bilateral contract compatibility was confirmed by readback. No provider-level behavior, authorization enforcement, durable transport, notification, runtime installation, or longitudinal effectiveness was demonstrated.

> Lineage: derived from [Moon Source origin](https://github.com/luahelenammc/Moon-Source/blob/21d8582dad1a85e04a8d5ed86153d104db2287b0/agentic/VALIDATION_MATRIX.md). The composition method belongs to Moon Agentic under the coordinated succession contract; Source retains individual continuity and schema authority.

## Collective extension

See [collective validation](COLLECTIVE_VALIDATION.md) and `tests/test_collective_reference.py`. Previous PASS statements apply only to their recorded baseline. Host-dependent gates remain NOT_RUN.

## 1.2.0-rc.1 stacked candidate

The candidate is stacked on open PR #1. Its new checks are structural and synthetic; they do not prove a live transport, persistent host or event consumer.

| Delta | Result | Evidence and boundary |
|---|---|---|
| MA-01 role/time-scale separation | PASS — structural | `test_episodic_and_persistent_roles_remain_orthogonal`; labels do not create identities, permissions or host persistence. |
| MA-02 bounded persistent-to-episodic delegation | PASS — structural | `test_delegation_state_does_not_replace_acceptance`; documentation preserves READY/QUEUED without transport evidence and originating-root acceptance. No dispatch was attempted. |
| MA-03 mission continuity binding | NO_DELTA | Existing Source envelope, registry, checkpoint and return bus remain authoritative; no second registry or schema field was added. |
| MA-04 event admission and replay boundary | PASS — structural | `test_event_admission_is_separate_from_external_authority`; event stage separation, pause/revocation and dedup are documented. No webhook, schedule or event consumer was created. |
| MA-05 causal return and feedback | NO_DELTA | Existing causal-state module and its synthetic gate remain unchanged; no longitudinal effect is claimed. |
| MA-06 cross-runtime accountability | NO_DELTA | Existing accountability, configuration/readback and return contracts remain unchanged; no installation or runtime was performed. |

Candidate commands executed after the delta: `python scripts/validate.py` — PASS; `python -m unittest discover -s tests -v` — PASS, 20 tests; `python scripts/build_packages.py --check` — PASS. The method and skill ZIPs and `downloads/SHA256SUMS` were regenerated; hashes are in the checksummed manifest. These are local tests of the hydrated PR #1 snapshot plus this candidate delta, not a GitHub Actions result.


### Independent reconciliation addendum — 2026-12-08

The structural marker checks above remain useful as documentation checks, not behavioral proof. The pure functions in `scripts/collective_reference.py` and `tests/test_federation_reconciliation.py` exercise synthetic decisions for R02 (bounded assignment and distinct transport/ACK), R18 (conflicting ownership), R19 (event replay, reordering, self-notification, uncertain effects), R20 (pause, revocation, expired grants), R21 (evidence ceiling), R22 (independent root acceptance), R23 (configuration versus installation), R24 (causal feedback), R25 (peer fallback and checkpoint), R26 (unchanged legacy fixture and pinned imports), R29 (simulation versus real delegation), and R30 (receipt replay/conflict). R01/R03–R17/R28 and economic R30 belong to AOP; R27 is a public-boundary diff review, not proof of runtime privacy. These tests do not authorize actions, prove actual transport or provide distributed locking. A reference outcome is not a dispatch or grant, and the authorized source/ledger owners remain responsible for actual effects and liabilities. The candidate remains stacked on PR #1; acceptance of one PR does not activate the peer contract. Require fresh CI for this revision.
