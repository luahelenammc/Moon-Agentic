# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import argparse,hashlib,io,zipfile
ROOT=Path(__file__).resolve().parents[1]
def members():
    roots=["README.md","START_HERE.md","MOON_AGENTIC.md","ARCHITECTURE.md","ECOSYSTEM.md","LICENSING.md","NOTICE","PUBLIC_BOUNDARY.md","PROVENANCE.json","CHANGELOG.md","REUSE.toml","scripts/collective_reference.py"]
    return sorted(roots+[p.relative_to(ROOT).as_posix() for d in ("docs","contracts","registry","examples","LICENSES") for p in (ROOT/d).rglob("*") if p.is_file()])
def build(skill=False):
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w",compression=zipfile.ZIP_STORED) as z:
        def add(name,data):
            i=zipfile.ZipInfo(name,(2026,12,1,0,0,0)); i.external_attr=0o644<<16
            z.writestr(i,data)
        if skill: add("moon-agentic/SKILL.md",(ROOT/"skills/moon-agentic/SKILL.md").read_bytes())
        for p in members(): add(("moon-agentic/references/" if skill else "")+p,(ROOT/p).read_bytes())
    return b.getvalue()
def outputs():
    files={"moon-agentic-method.zip":build(False),"moon-agentic-skill.zip":build(True)}
    files["SHA256SUMS"]="".join(f"{hashlib.sha256(v).hexdigest()}  {k}\n" for k,v in sorted(files.items())).encode()
    return files
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--check",action="store_true");args=parser.parse_args()
    out=ROOT/"downloads"
    for name,raw in outputs().items():
        if args.check:
            assert (out/name).is_file() and (out/name).read_bytes()==raw, f"stale or missing distribution: {name}"
        else:
            out.mkdir(exist_ok=True);(out/name).write_bytes(raw)
        print(name,hashlib.sha256(raw).hexdigest())
if __name__=="__main__": main()
