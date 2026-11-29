# Sources and scope
Direct mirrors under references/engines/ preserve selected original text and code files with original paths. Complete upstream repositories and executable tools are preserved on the full-upstream branch. The cloud package retains original non-executable references and license notices.
- adhd-responder: https://github.com/dean652/claude-adhd-skill/tree/63c035e2fc49d84e97e7daeab2178bcb23d0dba1
- dxskills: https://github.com/sounny/dxskills/tree/725e548b8ed047899eff0e9695807981984e8d23
- caveman: https://github.com/JuliusBrussee/caveman/tree/4df9715b97f1e7bfb2d5ca8a25a3a4526a8f977e
- visual-explainer: https://github.com/nicobailon/visual-explainer/tree/916b21212eac7ed002d00ef5dd12695099775521
ADHD Responder, DxSkills, and Visual Explainer declare MIT at root. Caveman declares Apache-2.0 with historical MIT and third-party notices. Retain all original license/NOTICE files. No blanket file-level license audit has been performed. Complete upstream repositories include other files not mirrored here: DxSkills applications, prompts, large script collection and binary assets; Caveman runtime, middleware, ancillary scripts, and other tools; Visual Explainer host extension, packaging and repo-level tooling. These remain available from pinned upstream checkouts on full-upstream. Direct copies do not imply complete runnable dependencies or endorsement.


Cloud package exclusions (available on full-upstream):
- engines/dxskills/skills/dx-voice/scripts/voice_transcribe.py
- engines/visual-explainer/package.json
- engines/visual-explainer/plugins/visual-explainer/kit/ask.js
- engines/visual-explainer/plugins/visual-explainer/kit/ask.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/files.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/flow.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/html.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/kit.js
- engines/visual-explainer/plugins/visual-explainer/kit/look.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/machine.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/render.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/reply.js
- engines/visual-explainer/plugins/visual-explainer/kit/tags.mjs
- engines/visual-explainer/plugins/visual-explainer/kit/vendor/pele.mjs
- engines/visual-explainer/plugins/visual-explainer/mcp/server.mjs
- engines/visual-explainer/plugins/visual-explainer/plan/plan.js
- engines/visual-explainer/plugins/visual-explainer/plan/render.mjs
- engines/visual-explainer/plugins/visual-explainer/pptx/export.mjs
- engines/visual-explainer/plugins/visual-explainer/video/driver.js
- engines/visual-explainer/plugins/visual-explainer/video/media.mjs
- engines/visual-explainer/plugins/visual-explainer/video/render.mjs
Nested skill manifests are renamed workflow.md without changing their content.
