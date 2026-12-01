<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Migration and compatibility

Baseline: [Moon Source 21d8582dad1a](https://github.com/luahelenammc/Moon-Source/blob/21d8582dad1a85e04a8d5ed86153d104db2287b0/agentic/README.md) and [AOP 6fe12dcb5795](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/agentic/README.md). Preserve shared project and contract IDs and all three existing schema owners. The [historical compatibility receipt](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/6fe12dcb579556e875817aadc13e120f144f5224/agentic/COMPATIBILITY_RECEIPT.md) proves only its own recorded pair, not current live behavior.

Cutover order: foundation and license review → offline structural tests and package checks → pinned peer compatibility → origin PRs preserving canonical base methods, schema paths, offline fallbacks and legacy links → maintainer acceptance → downstream atlas and site readback. Before acceptance this repo is a candidate; after acceptance it owns composition. No existing path is deleted before a successor is accepted. Do not make a claim of automatic synchronization.

If a peer is unavailable, hold only dependent work; if a hash or contract differs, retain checkpoint and require a new compatibility decision. Historical snapshots cannot govern a changed live peer. Rollback reverts only the affected projection using its verified baseline; never overwrite unrelated concurrent edits.

## Coordinated review set

- [Moon Source #139](https://github.com/luahelenammc/Moon-Source/pull/139): integrated governance family and discovery repair.
- [AOP #10](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/pull/10): operational architecture and successor discovery.
- [Moon Cortex #48](https://github.com/luahelenammc/Moon-Cortex/pull/48): bilingual atlas, registry and personalized bootstrap.
- [PRISMA #4](https://github.com/luahelenammc/PRISMA/pull/4): ecosystem references.
- [LUAHELENA #113](https://github.com/luahelenammc/LUAHELENA/pull/113): professional website projections.

These PRs implement discovery and identity integration. They do not by themselves enact semantic succession of the legacy organs. The source authorities remain unchanged until an explicit, validated coordinated cutover.
