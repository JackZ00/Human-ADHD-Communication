# Routing and conflict resolution
An engine is a library, not a mandatory stage. Use the root SKILL.md fast path first. All paths below are relative to repository root. Original communication workflows are directly visible under engines/. Full upstream repositories remain pinned under upstream/; never load them by default.

| Trigger | Original workflow | Stop condition |
|---|---|---|
| Raw fragments, brainstorming, /dx dump, napkin, spec | engines/dxskills/skills/dx-dump/SKILL.md; matching template only if needed | structured intent and actions |
| Long document, /dx read, finance | engines/dxskills/skills/dx-read/SKILL.md; matching template as needed | evidence and decision distilled |
| Voice memo, /dx voice | engines/dxskills/skills/dx-voice/SKILL.md; transcription tool only if audio is not already transcribed | transcript grounded and organized |
| Essential ambiguity, /dx ask | engines/dxskills/skills/dx-interview/SKILL.md | required inputs obtained; do not interview if known |
| Correspondence, /dx write | engines/dxskills/skills/dx-write/SKILL.md | authentic usable draft |
| Spatial concept, /dx map, storyboard, taxonomy | engines/dxskills/skills/dx-map/SKILL.md; matching template if needed | relationships clear |
| Complex text organization | engines/adhd-responder/skill.md | scannable answer |
| Explicit terse mode, technical compression | engines/caveman/skills/caveman/SKILL.md | no lost payload |
| Explicit ultra or wenyan | engines/caveman/skills/ultracave/SKILL.md or engines/caveman/skills/megacave/SKILL.md | requested mode only |
| Complex visual explanation | engines/visual-explainer/plugins/visual-explainer/SKILL.md | rendering and inspection complete |

Visual dependency rule: for HTML follow the original skill's required kit/style-guide references; add only the references selected by its figure type and the matching command for plan, diff, recap, compare, state machine, slides or video. Slides/video only when requested. Use original renderer and its documented checks if supported. Do not inspect CSS/JS merely to author a page. No unnecessary HTML for a simple answer. If no renderer, deliver inline diagram or text and disclose limitation.

Overlap: root owns common answer-first, one-idea, no filler, accessible reading order. ADHD owns detailed response structures and self-check; Dx owns input compilation and authentic voice; Caveman owns exact technical payload and compression exceptions; Visual Explainer owns visual artifact production. Do not repeat common checks in output. Upstream automatic activation, persistent modes, update checks and default tool actions do not override JZ routing. Honor explicit user-selected mode within supported host/session; do not pretend hooks exist. Preserve all upstream resources but do not auto-enable unrelated middleware, proxy, background services, IDE extensions, or agents. Explicit requests for those capabilities require separate authorization and original documentation.

Budget: zero reference files on fast path; one primary engine on ordinary specialist path; additional files only for a concrete missing capability or required dependency. Before each extra read ask internally: what output requirement cannot be satisfied without this file? If none, stop. File count is a diagnostic, not a hard cap on required visual dependencies. Runtime cache/token accounting is host-specific. Never promise savings without usage evidence.
