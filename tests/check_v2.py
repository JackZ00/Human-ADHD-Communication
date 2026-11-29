from pathlib import Path
root=Path(__file__).resolve().parents[1]
core=(root/"SKILL.md").read_text(encoding="utf-8")
assert core.startswith("---\nname: human-adhd-communication\n")
paths=["engines/adhd-responder/skill.md","engines/caveman/skills/caveman/SKILL.md","engines/caveman/skills/ultracave/SKILL.md","engines/caveman/skills/megacave/SKILL.md","engines/visual-explainer/plugins/visual-explainer/SKILL.md"]
paths += [f"engines/dxskills/skills/dx-{x}/SKILL.md" for x in ("dump","read","voice","interview","write","map")]
for p in paths:
    assert (root/p).is_file(), p
for n in ("adhd-responder","dxskills","caveman","visual-explainer"):
    assert (root/"engines"/n/"LICENSE").is_file(), n
print("PASS: direct entry files and root licenses. Runtime not tested.")
