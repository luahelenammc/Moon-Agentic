<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Resource and routing interface

Use [AOP routing](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/ADAPTIVE_ORCHESTRATION_PROTOCOL.md), [ARG](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/docs/ADAPTIVE_RESOURCE_GOVERNANCE.md), [Dual Yield](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/agentic/DUAL_YIELD_GOVERNANCE.md) and the [resource controller method](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/agentic/RESOURCE_CONTROLLER_AND_ROUTING.md) as the authorities for execution and economics.

The fleet coordinator supplies eligible task metadata and source-owned mission reference, not a numeric grant. A resource governance controller may observe a pool, rank eligible work and propose admission; only its acknowledged writer mutates the ledger. Keep pool cycle separate from writer epoch, preserve reserve, outstanding commitments and uncertainty margin; never infer comparability from model brands or token labels. Unknown, stale or incomparable evidence blocks numeric proposals. Dual Yield avoids waste on both sides without inventing work, consuming protected reserve or waking paused agents.

A routing failure preserves mandate, accepted artifacts, source revision and checkpoint; a newly observed and authorized route may be proposed. Reconcile prior in-flight effects before rerouting. If the primary already succeeded use NO_DISPATCH. No trigger or resource admission follows from a packet.

Fleet rollout is owned here at the composition layer; AOP retains its economic and execution rules. See [accountability and configuration](ACCOUNTABILITY_AND_CONFIGURATION.md).

## Fleet policy boundary

The federation owns the coordination of a proposed rollout, per-agent install receipts and reconciliation. AOP owns routing, fallback, resource governance and its ledger; it must never be read as a second fleet authority. Configuration rollout details live in [Accountability and Configuration](ACCOUNTABILITY_AND_CONFIGURATION.md). Retain manual pauses and never infer execution or effectiveness from configuration readback.
