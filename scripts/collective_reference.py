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


def assignment_gate(r):
    """Synthetic eligibility only; never dispatches or issues a grant."""
    if not isinstance(r, dict):
        return "INVALID"
    if r.get("lifecycle") != "active" or r.get("mandate_valid") is not True:
        return "HOLD_LIFECYCLE_OR_MANDATE"
    if r.get("resource_required") is True and (
        r.get("grant_current") is not True or not _text(r.get("grant_ref"))
    ):
        return "HOLD_RESOURCE"
    if not all(_text(r.get(k)) for k in ("work_id", "mission_owner", "origin_root_ref",
                                        "executor_ref", "mandate_ref", "checkpoint_ref")):
        return "HOLD_EVIDENCE"
    claims = r.get("claimants")
    if not isinstance(claims, list) or not all(_text(c) for c in claims):
        return "HOLD_CLAIMANTS"
    if set(claims) != {r["mission_owner"]}:
        return "HOLD_CLAIMANTS"
    if r.get("coordinator_persistent") is True and not all(
        _text(r.get(k)) for k in ("coordinator_ref", "continuity_readback_ref")
    ):
        return "HOLD_CONTINUITY"
    if r.get("realization") not in {"delegated", "persistent", "adaptive_ecology"}:
        return "HOLD_ACTUAL_EXECUTOR"
    if r.get("capability_observed") is not True or r.get("permission_observed") is not True:
        return "HOLD_AUTHORITY_OR_CAPABILITY"
    return "REQUIRES_INDEPENDENT_AUTHORIZATION"

def packet_state(r):
    """Conservative evidence ceiling; no claimed state promotes itself."""
    if r.get("transport_observed") is not True:
        return "READY"
    if r.get("receiver_ack_observed") is not True:
        return "DISPATCHED"
    if r.get("receipt_observed") is True:
        if (r.get("independent_readback") is True
            and _text(r.get("origin_root_ref"))
            and r.get("acceptance_owner") == r["origin_root_ref"]
            and r.get("acceptance") == "ACCEPTED"):
            return "ACCEPTED"
        return "RETURNED"
    return "RUNNING_REPORTED" if r.get("running_reported") is True else "ACK"

def event_gate(r, admitted_events=frozenset(), admitted_work=frozenset()):
    """Read-only proposal. The authorized receiver owns actual deduplication."""
    if not all(_text(r.get(k)) for k in ("source_ref", "event_id", "work_id")):
        return "INVALID"
    event_key = (r["source_ref"], r["event_id"])
    if r.get("own_administrative_event") is True:
        return "IGNORE_SELF"
    if r.get("lifecycle") != "active" or r.get("mandate_valid") is not True:
        return "HOLD_LIFECYCLE_OR_MANDATE"
    if r.get("effect_uncertain") is True:
        return "RECONCILE_EFFECT"
    if event_key in admitted_events or r["work_id"] in admitted_work:
        return "DUPLICATE_OR_EXISTING_WORK"
    if r.get("trigger_observed") is not True or r.get("eligible") is not True:
        return "RECEIVED_ONLY"
    if assignment_gate(r) != "REQUIRES_INDEPENDENT_AUTHORIZATION":
        return "ELIGIBLE_ONLY"
    if r.get("mission_admission_observed") is not True:
        return "ELIGIBLE_ONLY"
    # Even observed admission does not itself authorize an external action.
    return "ADMITTED_REQUIRES_ACTION_AUTHORIZATION"

def configuration_status(r):
    if r.get("install_readback") is not True:
        return "DESIGNED" if not r.get("dispatch_observed") else "DISPATCHED"
    return "INSTALLED_VERIFIED"

def reconcile_receipt(r, accepted_receipts):
    """Idempotent reporting reference; never resolves economic liability."""
    if not all(_text(r.get(k)) for k in ("mission_ref", "message_id", "receipt_id", "checkpoint_ref")):
        return "HOLD_EVIDENCE", accepted_receipts
    key = (r["mission_ref"], r["message_id"], r["receipt_id"])
    if key in accepted_receipts:
        return "DUPLICATE", accepted_receipts
    if packet_state(r) != "ACCEPTED":
        return "HOLD_ACCEPTANCE", accepted_receipts
    if any(k[:2] == key[:2] for k in accepted_receipts):
        return "HOLD_RECEIPT_CONFLICT", accepted_receipts
    return "ACCEPTED_REFERENCE", accepted_receipts | {key}
