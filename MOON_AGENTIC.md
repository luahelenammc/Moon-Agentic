<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Moon Agentic — federated agentic architecture

Version: 1.2.0-rc.1
Project ID: federated-agentic-governance
Contract: agentic-governance/1
Status: stacked public release candidate; depends on open PR #1 (1.1.0-rc.1). Composition succession remains governed by the matching origin markers and [compatibility receipt](docs/COMPATIBILITY_RECEIPT.md).

## Purpose

Coordinate existing bounded agents over time without merging their source authority, operational authority or resource ledgers. A mission is a bounded transfer of responsibility, not a transfer of sovereignty.

## Authority

Moon Source owns live source, mandate continuity, envelope and registry semantics, source mutation and readback. AOP owns routing, effort, fallback, resource admission, ARG ledger, grant schema, and execution acceptance discipline. Moon Agentic owns only cross-organ composition, fleet coordination, communication lifecycle, aggregate accountability and compatibility. The originating Control Root accepts results; the authorized human or domain owner retains mandate and mutation authority. A resource controller is not a second root or ledger writer. No cross-repository release control is implied.

## Activation

Use fleet composition only if genuine plural or cross-runtime coordination requires it. Standalone Source or AOP continues without additional fields or overhead. Observe actual capability and authorization separately; do not infer either from account, role, manifest, name or schema. Verify peer versions, digests and authority before a dependent action. If peer unavailable or incompatible, preserve checkpoint, block dependent action only, report precise status, continue authorized standalone work.

## Composed cycle

- Discover metadata and scope; keep restricted corpus and thematic state with sovereign sources. Separate lifecycle (active, paused, decommissioned) from work status.
- Prepare an idempotent envelope with stable message and correlation IDs, mandate, source revision, expiry, privacy, trigger and optional resource reference; no packet authenticates its sender or creates a trigger.
- AOP evaluates route and conditional resource admission. Only the acknowledged pool writer grants resources. No double-counted commitments, invented backlog or spending to maximize utilization. Paused agents stay paused.
- Use actual authorized transport; distinguish READY, HOLD, DISPATCHED, ACK, RUNNING, RETURNED, ACCEPTED/CLOSED, BLOCKED, CANCELLED and EXPIRED. Replay never repeats effects. Changed mission receives a new message ID and a supersession reference.
- A persistent coordinator may hand a bounded mission to an episodic executor; the originating Control Root retains acceptance. Roles and time scale describe function, not identity, authorization or host persistence.
- Recover the source checkpoint and stable work-unit cursor; reroute only with observed capability and separate authorization. Do not retry unverified external effects. NO_SOURCE_DELTA is not NO_ELIGIBLE_MISSION; missing report is neither.
- The root pulls and independently verifies source/report revisions, evidence and disposition; accept, reject or hold. AOP reconciles liabilities separately. Aggregate metadata may report status without acquiring source, grant or execution authority.
- Roll out bounded configuration changes individually, preserve unrelated concurrent state and manual pauses, obtain readback per agent, and reconcile or roll back. Distinguish design, dispatch, partial install, verified installation and observed effectiveness.

## First use

Use [START_HERE.md](START_HERE.md) and the [federation bootstrap](docs/FEDERATION_BOOTSTRAP.md). Verify the live origin manifests and the composition succession marker before dependent work. If either marker is absent or differs, retain the previous governing method and checkpoint; do not assume cutover or live compatibility.

## Modules

[Registry and continuity](docs/FEDERATED_CONTINUITY.md) · [Communication and return bus](docs/COMMUNICATION_AND_RETURN_BUS.md) · [Accountability and rollout](docs/ACCOUNTABILITY_AND_CONFIGURATION.md) · [Resource and routing interface](docs/RESOURCE_INTERFACE.md) · [Bootstrap](docs/FEDERATION_BOOTSTRAP.md) · [Validation](docs/VALIDATION_MATRIX.md).

## Temporal and role geometry

An **episodic** assignment is bounded to a mission or run. A **persistent** role is a longitudinal responsibility; it is operationally persistent only when a stable identity, authorized transport, recoverable state, valid mandate and readback are observed across runs. Time scale is orthogonal to realization class, model, host identity and lifecycle. Neither a role label nor a registry entry creates an agent, memory, schedule, permission or grant. See [adaptive agent formation](docs/ADAPTIVE_AGENT_FORMATION.md).

## Claims

Documentation and deterministic structural reference checks only. No hosted scheduler, live fleet, automatic cross-repo writes, provider integration, authentication, hard enforcement, savings, persistent consciousness or longitudinal effectiveness is claimed.

## Adaptive collective agency

Extend federation only when contextual team formation, lifecycle, collective governance or causal feedback materially helps. See [formation and realization](docs/ADAPTIVE_AGENT_FORMATION.md), [lifecycle](docs/AGENT_LIFECYCLE_INTELLIGENCE.md), [collective governance](docs/COLLECTIVE_GOVERNANCE.md), [causal feedback](docs/CAUSAL_STATE_AND_FEEDBACK.md), and the optional [PRISMA adapter](docs/PRISMA_DELIBERATION_ADAPTER.md). These methods govern proposals and composition; existing host, Source and AOP gates remain sovereign. [Validation](docs/COLLECTIVE_VALIDATION.md) separates reference checks from host proofs.
