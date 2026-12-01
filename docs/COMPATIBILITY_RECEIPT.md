# Composition succession and compatibility receipt

Observed on 2026-12-01. This is a bounded repository readback, not authorization, transport, installation, execution or evidence of effectiveness.

Shared project: `federated-agentic-governance`. Contract: `agentic-governance/1`. Succession marker: `moon-agentic-composition-succession/1`.

| Owner | Observed origin commit | Schema | SHA-256 (validated by foundation CI) | Git blob at origin and imported copy |
|---|---|---|---|---|
| Moon Source | `21d8582dad1a85e04a8d5ed86153d104db2287b0` | mission-envelope | `c9859e1df8f32e2aea61a94e35f08478880cb9661a190f988c2d785cc17c7bae` | `c84fc187507ab77719fdb5874e15d750c57efb7e` |
| Moon Source | same | agent-registry | `65bce09b90c41f636d1fb4c5d9e57916188cda3c918161a722b46ac46e84efdd` | `dd2d6f6086916edf9e02589eff83699cc0030c48` |
| AOP | `6fe12dcb579556e875817aadc13e120f144f5224` | resource-grant | `34c991a338b444ee2df3eae98dff41c41a135dbc744d8f5c5ef0aaf656b00c61` | `6024582a5f758d967d8a003a259b1596bab545ad` |

Imported copies at Moon Agentic commit `48bbe566d156e6ded0d4588752c025291ba51e13` had exactly the same Git blob IDs. Foundation [CI](https://github.com/luahelenammc/Moon-Agentic/actions/runs/46762695712) passed the local SHA-256, test and distribution checks. Origin manifest identities, shared contract and reciprocal import pins were inspected at the same baseline.

This receipt confirms the observed bytes and declarations. It does not confirm a newer release or the live availability of a peer. Offline compatibility remains PARTIAL; recheck live manifests, versions, and hashes before dependent work.

## Activation and recovery

Composition authority transfers to Moon Agentic only when the matching marker is published in both origin manifests at their canonical paths. The marker never changes ownership of the envelope, registry or resource-grant schemas. Until both markers are observed, the existing governing methods remain in force. If a later marker or schema differs, hold the affected dependent work and preserve the last checkpoint; use the appropriate standalone method.

Legacy paths stay readable, with prior rules available at the pinned origin commits and compatibility snapshots clearly designated as non-current composition authority. This is a coordinated repository transition, not a runtime activation.
