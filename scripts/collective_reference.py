# SPDX-License-Identifier: Apache-2.0
"""Non-authorizing structural gates. References require external verification."""
CONTRACT = "deliberation-receipt/1"

def _text(x):
    return isinstance(x, str) and bool(x.strip())

def bridge_gate(r):
    if not isinstance(r, dict):
        return "INVALID"
    if r.get("contract") != CONTRACT or r.get("peer_compatibility") != "CONFIRMED":
        return "HOLD_PEER"
    if not all(_text(r.get(k)) for k in ("receipt_ref", "round_id", "source_revision", "origin_root_ref")):
        return "INVALID"
    if type(r.get("revision")) is not int or r["revision"] < 1:
        return "INVALID"
    ids = r.get("candidate_work_ids")
    if not isinstance(ids, list) or not all(_text(x) for x in ids) or len(set(ids)) != len(ids):
        return "INVALID"
    if r.get("decision") == "no_delta":
        return "INVALID" if ids else "NO_CANDIDATE"
    if r.get("decision") not in {"candidate", "unresolved"} or r.get("work_id") not in ids:
        return "INVALID"
    if not _text(r.get("mandate_ref")) or r.get("transport_observed") is not True:
        return "HOLD_AUTHORITY_OR_TRANSPORT"
    if r.get("realization") not in {"delegated", "persistent", "adaptive_ecology"}:
        return "HOLD_ACTUAL_EXECUTOR"
    return "REQUIRES_INDEPENDENT_AUTHORIZATION"

def formation_gate(r):
    if not isinstance(r, dict):
        return "INVALID"
    if r.get("lifecycle") != "active":
        return "HOLD_LIFECYCLE"
    if r.get("realization") not in {"delegated", "persistent", "adaptive_ecology"}:
        return "HOLD_ACTUAL_EXECUTOR"
    required, observed = r.get("required_capabilities"), r.get("observed_capabilities")
    if not isinstance(required, list) or not isinstance(observed, list) or not all(_text(x) for x in required + observed):
        return "INVALID"
    if not set(required) <= set(observed):
        return "HOLD_CAPABILITY"
    if not all(_text(r.get(k)) for k in ("worker_ref", "capability_observation_ref", "mandate_ref", "permission_ref")):
        return "HOLD_EVIDENCE"
    if r.get("realization") in {"persistent", "adaptive_ecology"} and not all(_text(r.get(k)) for k in ("agent_id", "checkpoint_ref", "trigger_ref")):
        return "HOLD_CONTINUITY"
    return "REQUIRES_INDEPENDENT_AUTHORIZATION"

def feedback_gate(r):
    if not isinstance(r, dict):
        return "INVALID"
    if r.get("evidence_class") != "observed":
        return "NOT_DEMONSTRATED"
    fields = ("event_id", "observation_ref", "proposal_ref", "policy_ref", "effect_ref", "readback_ref", "checkpoint_ref", "later_decision_ref")
    if not all(_text(r.get(k)) for k in fields) or r.get("later_causal_event_id") != r.get("event_id") or r.get("later_decision_changed") is not True:
        return "NOT_DEMONSTRATED"
    return "REQUIRES_INDEPENDENT_VERIFICATION"
