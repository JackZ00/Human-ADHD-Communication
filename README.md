# Human-ADHD-Communication
Visual-first, concise, linear communication with on-demand original workflows.

## Where the original skills are
- engines/adhd-responder/skill.md — original response workflow.
- engines/dxskills/skills/ — six original skills with their templates.
- engines/caveman/skills/ — original compression workflows and modes.
- engines/visual-explainer/plugins/visual-explainer/ — original visual instructions, references, commands, templates and renderer files.
- upstream/ — pinned complete upstream repositories for additional features or dependencies not mirrored under engines/.

The engines directory is normal Git content, visible directly on GitHub. The upstream directory uses submodules and is optional for ordinary communication.

## Install
Clone this repository into a folder named jz-communication. Register ONLY the root SKILL.md; keep its relative paths. Do not auto-register every nested skill.
```sh
git clone https://github.com/JackZ00/JZ.git jz-communication
cd jz-communication
python3 tests/check_v2.py
```
If the repository has been renamed, use the new canonical URL. Initialize pinned full upstream checkouts only when needed:
```sh
git submodule update --init --recursive
```
Rendering or transcription may require dependencies and full upstream runtime; review their instructions before executing. No automatic install or execution. No Grok Bot runtime or token benchmark has been run.

## Routing
Simple reply: root only. Complex task: choose one original workflow, then only its needed references; stop when output requirements are met. See core/routing.md. Historical v1 is preserved in Git history; legacy references are not part of active routing.
