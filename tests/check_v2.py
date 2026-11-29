from pathlib import Path
import subprocess
root=Path(__file__).resolve().parents[1]
paths=["engines/adhd-responder/skill.md","engines/caveman/skills/caveman/SKILL.md","engines/caveman/skills/ultracave/SKILL.md","engines/caveman/skills/megacave/SKILL.md","engines/visual-explainer/plugins/visual-explainer/SKILL.md"]
paths += [f"engines/dxskills/skills/dx-{x}/SKILL.md" for x in ("dump","read","voice","interview","write","map")]
for p in paths:
    assert (root/p).is_file(), f"Missing {p}; initialize submodules"
pins={"adhd-responder":"63c035e2fc49d84e97e7daeab2178bcb23d0dba1","dxskills":"725e548b8ed047899eff0e9695807981984e8d23","caveman":"4df9715b97f1e7bfb2d5ca8a25a3a4526a8f977e","visual-explainer":"916b21212eac7ed002d00ef5dd12695099775521"}
for n,sha in pins.items():
    d=root/"engines"/n
    assert subprocess.check_output(["git","-C",str(d),"rev-parse","HEAD"],text=True).strip()==sha,n
    assert (d/"LICENSE").is_file(),n
print("PASS: pinned checkouts and entry paths. Runtime not tested.")
