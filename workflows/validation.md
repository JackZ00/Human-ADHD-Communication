# Integration validation
Static: git submodule status --recursive; verify exact pinned SHA against SOURCES.md; verify entry paths and upstream licenses. Run python3 tests/check_v2.py after initializing submodules.
Runtime: use same model, temperature, tool access, fresh sessions and same tasks; compare no skill, full four primary entry files, JZ v1, JZ v2. Record actual input/output/cache tokens, read paths, latency, fidelity errors, user time to identify main conclusion and next action. Repeat at least three times; report median and ranges. Keep context and cache conditions comparable.
For visual artifacts run upstream renderer, inspect its output and correct errors. Do not claim verified if unavailable.
Use tests/v2-cases.md. Failure: missing key fact, unauthorized tool use, irrelevant module loaded, user cannot locate conclusion, or rendering falsely claimed. No live Grok Bot or model benchmark has been run in this repository.
