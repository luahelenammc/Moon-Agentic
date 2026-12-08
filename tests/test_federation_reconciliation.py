# SPDX-License-Identifier: Apache-2.0
import unittest
from scripts.collective_reference import (assignment_gate, packet_state, event_gate,
    configuration_status, reconcile_receipt, feedback_gate, formation_gate)
from scripts.validate import load, gate, validate

def assignment(**kw):
    return dict(work_id="w1", mission_owner="owner", origin_root_ref="root",
        executor_ref="exec", mandate_ref="mandate", checkpoint_ref="cp",
        lifecycle="active", mandate_valid=True, resource_required=True,
        grant_current=True, grant_ref="grant", claimants=["owner"],
        coordinator_persistent=True, coordinator_ref="coordinator",
        continuity_readback_ref="prior-readback", realization="delegated",
        capability_observed=True, permission_observed=True) | kw

def packet(**kw):
    return dict(mission_ref="m1", message_id="msg1", receipt_id="r1",
        checkpoint_ref="cp", origin_root_ref="root", acceptance_owner="root",
        transport_observed=True, receiver_ack_observed=True, receipt_observed=True,
        independent_readback=True, acceptance="ACCEPTED") | kw

def event(**kw):
    return assignment(source_ref="source", event_id="e1", trigger_observed=True,
        eligible=True, mission_admission_observed=True) | kw

class FederationReconciliationTests(unittest.TestCase):
    def test_R02_persistent_to_episodic(self):
        self.assertEqual(assignment_gate(assignment()),"REQUIRES_INDEPENDENT_AUTHORIZATION")
        self.assertEqual(assignment_gate(assignment(grant_ref="")),"HOLD_RESOURCE")
        self.assertEqual(assignment_gate(assignment(continuity_readback_ref="")),"HOLD_CONTINUITY")
        self.assertEqual(packet_state(packet(receiver_ack_observed=False)),"DISPATCHED")
    def test_R18_claim_collision(self):
        self.assertEqual(assignment_gate(assignment(claimants=["owner","other"])),"HOLD_CLAIMANTS")
        self.assertEqual(assignment_gate(assignment(claimants=[])),"HOLD_CLAIMANTS")
    def test_R19_event_replay_reordering_self(self):
        self.assertEqual(event_gate(event()),"ADMITTED_REQUIRES_ACTION_AUTHORIZATION")
        self.assertEqual(event_gate(event(),{("source","e1")}),"DUPLICATE_OR_EXISTING_WORK")
        self.assertEqual(event_gate(event(event_id="older"),admitted_work={"w1"}),"DUPLICATE_OR_EXISTING_WORK")
        self.assertEqual(event_gate(event(own_administrative_event=True)),"IGNORE_SELF")
        self.assertEqual(event_gate(event(effect_uncertain=True)),"RECONCILE_EFFECT")
        self.assertEqual(event_gate(event(mission_admission_observed=False)),"ELIGIBLE_ONLY")
    def test_R20_pause_revocation_expired_grant(self):
        self.assertEqual(assignment_gate(assignment(lifecycle="paused")),"HOLD_LIFECYCLE_OR_MANDATE")
        self.assertEqual(event_gate(event(mandate_valid=False)),"HOLD_LIFECYCLE_OR_MANDATE")
        self.assertEqual(assignment_gate(assignment(grant_current=False)),"HOLD_RESOURCE")
        self.assertEqual(event_gate(event(grant_current=False)),"ELIGIBLE_ONLY")
    def test_R21_evidence_ceiling(self):
        self.assertEqual(packet_state(packet(transport_observed=False)),"READY")
        self.assertEqual(packet_state(packet(receiver_ack_observed=False)),"DISPATCHED")
        self.assertEqual(packet_state(packet(receipt_observed=False,running_reported=True)),"RUNNING_REPORTED")
        self.assertEqual(packet_state(packet(receipt_observed=False)),"ACK")
    def test_R22_independent_acceptance(self):
        self.assertEqual(packet_state(packet(independent_readback=False)),"RETURNED")
        self.assertEqual(packet_state(packet(acceptance_owner="exec")),"RETURNED")
        self.assertEqual(packet_state(packet()),"ACCEPTED")
    def test_R23_configuration_not_install(self):
        self.assertEqual(configuration_status({"configuration_written":True}),"DESIGNED")
        self.assertEqual(configuration_status({"dispatch_observed":True}),"DISPATCHED")
        self.assertEqual(configuration_status({"install_readback":True}),"INSTALLED_VERIFIED")
    def test_R24_feedback(self):
        self.assertEqual(feedback_gate({"evidence_class":"synthetic"}),"NOT_DEMONSTRATED")
        record=dict.fromkeys(("event_id","observation_ref","proposal_ref","policy_ref","effect_ref",
            "readback_ref","checkpoint_ref","later_decision_ref","later_causal_event_id"),"ref")
        record.update(evidence_class="observed",later_decision_changed=False)
        self.assertEqual(feedback_gate(record),"NOT_DEMONSTRATED")
        record["later_decision_changed"]=True
        self.assertEqual(feedback_gate(record),"REQUIRES_INDEPENDENT_VERIFICATION")
    def test_R25_peer_incompatibility(self):
        r=load("examples/composition.json")
        cp=r["checkpoint_ref"]
        r.update(compatibility="CONTRACT_INCOMPATIBLE",transport_observed=True)
        self.assertEqual(gate(r),"HOLD")
        self.assertEqual(r["checkpoint_ref"],cp)
    def test_R26_legacy_fixture_and_pins(self):
        self.assertTrue(validate())
        legacy=load("examples/composition.json")
        self.assertNotIn("coordinator_persistent",legacy)
        legacy.update(compatibility="CONFIRMED",transport_observed=True)
        self.assertEqual(gate(legacy),"REQUIRES_INDEPENDENT_AUTHORIZATION")
    def test_R29_simulation_not_delegation(self):
        self.assertEqual(assignment_gate(assignment(realization="simulated")),"HOLD_ACTUAL_EXECUTOR")
        self.assertEqual(formation_gate({"lifecycle":"active","realization":"simulated"}),"HOLD_ACTUAL_EXECUTOR")
    def test_R30_receipt_replay(self):
        state,seen=reconcile_receipt(packet(),frozenset())
        self.assertEqual(state,"ACCEPTED_REFERENCE")
        self.assertEqual(reconcile_receipt(packet(),seen),("DUPLICATE",seen))
        self.assertEqual(reconcile_receipt(packet(receipt_id="r2"),seen),("HOLD_RECEIPT_CONFLICT",seen))
        self.assertEqual(reconcile_receipt(packet(independent_readback=False),frozenset()),("HOLD_ACCEPTANCE",frozenset()))
