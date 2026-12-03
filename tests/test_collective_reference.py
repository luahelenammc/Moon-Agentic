# SPDX-License-Identifier: Apache-2.0
import json, pathlib, unittest
from scripts.collective_reference import bridge_gate, formation_gate, feedback_gate
ROOT = pathlib.Path(__file__).resolve().parents[1]

class CollectiveTests(unittest.TestCase):
    def setUp(self):
        self.r = json.loads((ROOT / "examples/deliberation-bridge.json").read_text())
    def test_peer_hold(self):
        self.assertEqual(bridge_gate(self.r), "HOLD_PEER")
    def test_no_implicit_authority(self):
        self.r["peer_compatibility"] = "CONFIRMED"
        self.assertEqual(bridge_gate(self.r), "HOLD_AUTHORITY_OR_TRANSPORT")
        self.r.update(mandate_ref="synthetic:mandate", transport_observed=True)
        self.assertEqual(bridge_gate(self.r), "REQUIRES_INDEPENDENT_AUTHORIZATION")
    def test_simulation_cannot_dispatch(self):
        self.r.update(peer_compatibility="CONFIRMED", mandate_ref="synthetic:mandate", transport_observed=True, realization="simulated")
        self.assertEqual(bridge_gate(self.r), "HOLD_ACTUAL_EXECUTOR")
    def test_no_delta(self):
        self.r.update(peer_compatibility="CONFIRMED", decision="no_delta", candidate_work_ids=[])
        self.assertEqual(bridge_gate(self.r), "NO_CANDIDATE")
    def test_paused(self):
        self.assertEqual(formation_gate({"lifecycle":"paused"}), "HOLD_LIFECYCLE")
    def test_missing_capability(self):
        self.assertEqual(formation_gate({"lifecycle":"active","realization":"delegated","required_capabilities":["read"],"observed_capabilities":[]}), "HOLD_CAPABILITY")
    def test_no_actual_executor(self):
        self.assertEqual(formation_gate({"lifecycle":"active","realization":"simulated"}), "HOLD_ACTUAL_EXECUTOR")
    def test_feedback_not_proven(self):
        self.assertEqual(feedback_gate({"evidence_class":"synthetic"}), "NOT_DEMONSTRATED")
    def test_feedback_needs_later_change(self):
        record = dict.fromkeys(("event_id", "observation_ref", "proposal_ref", "policy_ref", "effect_ref", "readback_ref", "checkpoint_ref", "later_decision_ref", "later_causal_event_id"),"synthetic:ref")
        record.update(evidence_class="observed", later_decision_changed=False)
        self.assertEqual(feedback_gate(record), "NOT_DEMONSTRATED")
        record["later_decision_changed"] = True
        self.assertEqual(feedback_gate(record), "REQUIRES_INDEPENDENT_VERIFICATION")
