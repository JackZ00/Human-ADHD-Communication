# JZ v2 — Communication Engine
The original four engines remain intact. JZ is the routing and conflict-resolution layer, not a replacement summary. The master branch retains v1.

## Install
```sh
git clone --branch v2 --recurse-submodules https://github.com/JackZ00/JZ.git jz
cd jz
python3 tests/check_v2.py
```
For an existing checkout: switch to v2, then git submodule update --init --recursive. Review upstream dependencies before executing tools. Do not install all four engines as auto-activated standalone skills. Register only JZ's root SKILL.md in your host, keeping the relative engine paths. The host must support on-demand file reads and must not inject all files into context. Git checkout size is not model input token count.

## Runtime
Simple queries: root only. Specialist needs: original engine instructions, plus only their selected dependencies. See core/routing.md for combinations. The legacy references/ directory and v1 tests are retained for comparison, not part of v2 routing.
No automatic updates or setup scripts. Update pins deliberately and rerun checks. Grok Bot compatibility and live token benchmarks remain unverified; see workflows/validation.md.
