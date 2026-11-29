from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
core = (root / "SKILL.md").read_text(encoding="utf-8")
assert core.startswith("---\nname: jz\n")
assert re.search(r"^description: .+", core, re.M)
refs = set(re.findall(r"references/[a-z]+\.md", core))
expected = {"references/" + x + ".md" for x in ("diagram","data","compare","html","distill")}
assert refs == expected, (refs, expected)
for p in sorted(refs | {"README.md","SOURCES.md","tests/cases.md"}):
    s = (root / p).read_text(encoding="utf-8")
    assert s.strip(), p
    print(p, len(s), "characters", len(s.encode("utf-8")), "bytes")
print("SKILL.md", len(core), "characters", len(core.encode("utf-8")), "bytes")
print("PASS: structural checks only; not runtime or token tests.")
