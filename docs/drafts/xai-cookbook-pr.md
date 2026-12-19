# xai-org/xai-cookbook pull request (only after a positive reply in the #883 thread)

## Layout

```
examples/photo-to-printable-part/
  README.md                 front matter below, then the README's sections
  cover.png                 docs/report.png
  python/                   this repository's pyproject.toml, src/, tests/, eval/
```

Run `uv run catalog/build.py` after adding it; don't edit the catalog or
`registry.yaml` by hand.

## Front matter

```yaml
---
title: Photo to Printable Part
seo_title: "Photo to 3D Printable CAD: Model Replacement Parts with the Grok API"
description: Turn photos of a broken part and one measurement into parametric CAD and a printable STL, then have Grok check renders against the photos and fix them.
type: app
level: intermediate
languages: [python]
capabilities: [image-understanding, structured-output, reasoning]
models: [grok-4.7]
env: [XAI_API_KEY]
icon: toolbox
cover: cover.png
video: VIDEO_HTTPS_MP4
authors: [OWNER_NAME]
date: PUBLISH_DATE
---
```

(`seo_title` is 68 characters and `description` 151, inside the schema's 75 and 160.)

## Title

[Content] Photo to Printable Part: parametric CAD from photos with Grok

## Description

Photos of a broken part and one known measurement go in; a parametric
build123d program, STEP, STL and 3MF files, and a printability report come out.
Grok reads the photos into a structured part spec, writes the CAD, and compares
renders with the photos round by round, like Screenshot to React Component
does for UIs. Mismatches that are just a wrong number are applied without
another call. The generated code runs in a sandbox, and the example includes
tests that try to escape it, plus an 8-part test set with known dimensions.

Setup: Python 3.12+, `pip install -e .` (build123d brings OpenCascade, about
900 MB), `XAI_API_KEY`. No other services.

Checklist:
- [ ] Ran end to end with a key: LIVE_RESULT
- [ ] Front matter filled in; `uv run catalog/build.py` run
- [ ] PR template used
