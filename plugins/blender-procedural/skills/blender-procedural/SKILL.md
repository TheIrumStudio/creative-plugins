---
name: blender-procedural
description: Build or revise procedural hard-surface models from natural-language briefs using Blender Python. Use for parameterized geometry, tapered hulls, repeated equipment, vertex occlusion and static .blend or .glb export. 블렌더 절차적 모델링, 선박과 구조물 제작 및 GLB 검증.
---

# Blender Procedural

Translate the brief into dimensions in metres, a front direction, a ground or water datum, and a list of named assemblies. Preserve any specified scale, pivot and triangle budget. When dimensions are unspecified, estimate from one explicit anchor and state the assumption.

## Choose a construction path

- For configurable props or structures, write a project-local JSON design following [the shape guide](references/design.md). Start with [the beacon](assets/beacon.json) for repeated parts and tapered sections. Keep separate assemblies where later editing matters.
- For a research vessel, use the Haemu recipe. For other curved or detailed models, copy the scripts to the working project and adapt [haemu.py](scripts/haemu.py) or replace its build function with a new design using [meshkit.py](scripts/meshkit.py). Work on the broad silhouette first. Vary stations to change a hull and derive railings from the same stations. Avoid scaling handrails and doors along with the entire hull.
- For existing scenes, build separately and import only the requested assemblies into a working copy. Keep the supplied source and installed skill intact.

## Build

Use a fresh background process with Blender 5.2 and the glTF exporter. Set SKILL to the folder containing this file. Give each run a new output directory.

```sh
blender -b --factory-startup --python-exit-code 1 -P "$SKILL/scripts/generate.py" -- --design design.json --out out/v01 --ao 0.4
```

For the original vessel, replace the arguments after the separator with `--haemu --out out/haemu`. Use a smaller occlusion radius for small props. Keep the default 2.45 metres for the reference vessel.

## Check and deliver

Compare report.json bounds with the brief in Blender XYZ coordinates and check mesh count and triangles. Inspect the front, side and an oblique view for floating supports, intersecting rails, inverted faces and gaps. Confirm GLB appearance in the target viewer if available. Report any unverified views. Share the design or changed scripts with model.blend, model.glb and the report. The model is static. Water and animation in the preview belong to a separate scene.

Keep the [noncommercial license](LICENSE) with redistributed material and identify modifications. Commercial use requires a separate paid agreement with The Irum Studio.
