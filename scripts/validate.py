# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def validate():
    m=load("registry/federation.json")
    assert m["project_id"]=="federated-agentic-governance"
    assert m["contract_versions"]==["agentic-governance/1"]
    assert m["compatibility_status"]=="PARTIAL"
    assert set(x["id"] for x in m["imports"])=={"mission-envelope","agent-registry","resource-grant"}
    for x in m["imports"]:
        raw=(ROOT/x["path"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==x["sha256"], x["id"]
        s=json.loads(raw)
        assert s.get("$id"), x["id"]
        assert x["authority"] in {"moon-source.agentic-continuity","aop.agentic-orchestration"}
    f=load("examples/composition.json")
    assert not f["transport_observed"] and f["disposition"]=="HOLD"
    assert gate(f)=="HOLD"
    return True
def gate(record):
    # Structural reference gate, never authorizes dispatch.
    if record.get("compatibility")!="CONFIRMED" or not record.get("transport_observed"):
        return "HOLD"
    if not all(record.get(k) for k in ("mission_ref","origin_root_ref","source_revision","checkpoint_ref")):
        return "HOLD"
    return "REQUIRES_INDEPENDENT_AUTHORIZATION"
if __name__=="__main__":
    validate()
    print("Offline contract snapshots and conservative gate: PASS")
