# SPDX-License-Identifier: Apache-2.0
import unittest
from scripts.validate import validate,gate,load,succession_ready
class ContractTests(unittest.TestCase):
    def test_pins(self): self.assertTrue(validate())
    def test_missing_peer(self): self.assertEqual(gate(load("examples/composition.json")),"HOLD")
    def test_incompatible(self):
        f=load("examples/composition.json"); f.update(compatibility="CONTRACT_INCOMPATIBLE",transport_observed=True)
        self.assertEqual(gate(f),"HOLD")
    def test_no_trigger(self):
        f=load("examples/composition.json"); f["compatibility"]="CONFIRMED"
        self.assertEqual(gate(f),"HOLD")
    def test_never_authorizes(self):
        f=load("examples/composition.json"); f.update(compatibility="CONFIRMED",transport_observed=True)
        self.assertEqual(gate(f),"REQUIRES_INDEPENDENT_AUTHORIZATION")
    def test_missing_checkpoint(self):
        f=load("examples/composition.json"); f.update(compatibility="CONFIRMED",transport_observed=True,checkpoint_ref="")
        self.assertEqual(gate(f),"HOLD")

    def test_succession_requires_both_markers(self):
        m={'composition_succession':{'id':'moon-agentic-composition-succession/1'}}
        self.assertFalse(succession_ready(m, {}))
        self.assertFalse(succession_ready({}, m))
        self.assertTrue(succession_ready(m, m))

    def test_stacked_candidate_keeps_shared_contract_version(self):
        manifest=load("registry/federation.json")
        self.assertEqual(manifest["version"],"1.2.0-rc.1")
        self.assertEqual(manifest["contract_versions"],["agentic-governance/1"])
        self.assertEqual(manifest["compatibility_status"],"PARTIAL")
