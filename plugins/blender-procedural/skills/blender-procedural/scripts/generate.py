"""Build one asset in a clean Blender background process."""
import argparse
import json
import math
from pathlib import Path
import re
import struct
import sys

import bpy

HERE = Path(__file__).resolve().parent


def positive(x):
    if type(x) not in (int, float) or not math.isfinite(x) or x <= 0:
        raise ValueError(f"Expected positive finite length, got {x!r}")
    return x


def point(xyz):
    if not isinstance(xyz, list) or len(xyz) != 3 or not all(
        type(n) in (float, int) and math.isfinite(n) for n in xyz
    ):
        raise ValueError(f"Expected three finite coordinates, got {xyz!r}")
    return xyz


def component(kit, shape, material, args, shift):
    """Translate each parameterized part into a mesh buffer."""
    def moved(xyz):
        return tuple(a + b for a, b in zip(point(xyz), shift))

    if shape == "box":
        center, size, corner = args
        lengths = [positive(x) for x in point(size)]
        if not 0 <= corner < min(lengths[:2]) / 2:
            raise ValueError("Corner cut must fit inside the footprint")
        kit.box(*moved(center), *lengths, material, corner)
    elif shape == "beam":
        start, end, r1, r2 = args
        if start == end:
            raise ValueError("Beam endpoints must differ")
        kit.pole(moved(start), moved(end), positive(r1), material, 32, positive(r2))
    elif shape == "ring":
        center, radius, tube, axis = args
        if positive(radius) <= positive(tube) or axis not in (0, 1, 2):
            raise ValueError("Ring radius must exceed tube radius, axis 0/1/2")
        kit.donut(*moved(center), radius, tube, material, axis, 48)
    elif shape == "ellipsoid":
        center, radii = args
        x, y, z = [positive(r) for r in point(radii)]
        kit.ball(*moved(center), x, material, y/x, z/x, 24)
    elif shape == "loft":
        rings, = args
        kit.loft([[moved(p) for p in ring] for ring in rings], material)
    else:
        raise ValueError(f"Unknown part type {shape!r}")


def design(kit, path):
    spec = json.loads(path.read_text(encoding="utf-8"))
    if set(spec) != {"materials", "groups"}:
        raise ValueError("Expected materials and groups")
    for name, rgb in spec["materials"].items():
        if not re.fullmatch("[0-9a-fA-F]{6}", rgb):
            raise ValueError(f"Bad colour for {name}")
        kit.mat(name, rgb)
    for name, parts in spec["groups"].items():
        if not parts:
            raise ValueError(f"Empty group {name}")
        for part in parts:
            if set(part) - {"shape", "args", "material", "repeat"}:
                raise ValueError(f"Unexpected part keys in {name}")
            count, step = part.get("repeat", [1, [0, 0, 0]])
            if type(count) is not int or not 1 <= count <= 256:
                raise ValueError("Repeat count must be an integer from 1 to 256")
            material = part["material"]
            if material not in kit.mats:
                raise ValueError(f"Unknown material {material}")
            for i in range(count):
                component(kit, part["shape"], material, part["args"],
                          [i * x for x in point(step)])
        kit.finish(name)


def verify_glb(path, meshes, triangles):
    data = path.read_bytes()
    magic, version, size, chunk_size, kind = struct.unpack_from("<4sIII4s", data)
    if (magic, version, size, kind) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError("Invalid GLB header")
    doc = json.loads(data[20:20 + chunk_size])
    if len(doc["meshes"]) != len(meshes):
        raise ValueError("Mesh count changed on export")
    indices = 0
    for mesh in doc["meshes"]:
        for p in mesh["primitives"]:
            if p.get("mode", 4) != 4 or not {"POSITION", "NORMAL", "COLOR_0"} <= p["attributes"].keys():
                raise ValueError("Expected triangles with normals and vertex colours")
            indices += doc["accessors"][p["indices"]]["count"]
    if indices != triangles * 3:
        raise ValueError(f"Triangle count changed on export ({indices} indices)")


def main():
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("Use a fresh background process without an input .blend")
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--haemu", action="store_true")
    source.add_argument("--design", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    parser.add_argument("--ao", type=float, default=2.45, help="Occlusion radius, metres")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    root = args.out.resolve()
    if root.exists():
        raise FileExistsError("Choose a new --out directory")
    positive(args.ao)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    sys.path.insert(0, str(HERE))
    import meshkit as kit
    if args.haemu:
        import haemu
        haemu.build()
    else:
        design(kit, args.design)
    if not kit.meshes:
        raise ValueError("Empty design")
    coords = [v.co for m in kit.meshes for v in m.vertices]
    if not all(math.isfinite(n) for v in coords for n in v):
        raise ValueError("Non-finite geometry")
    bounds = [[fn(axis) for axis in zip(*coords)] for fn in [min, max]]
    triangles = sum(len(f.vertices) - 2 for m in kit.meshes for f in m.polygons)
    kit.occlude(args.ao)
    root.mkdir(parents=True, exist_ok=False)
    glb = root / "model.glb"
    bpy.ops.export_scene.gltf(filepath=str(glb), export_format="GLB",
                              export_vertex_color="ACTIVE", export_materials="EXPORT",
                              export_yup=True)
    verify_glb(glb, kit.meshes, triangles)
    if "FINISHED" not in bpy.ops.wm.save_as_mainfile(
        filepath=str(root / "model.blend"), compress=True
    ):
        raise RuntimeError("Failed to save .blend")
    report = dict(meshes=[m.name for m in kit.meshes], triangles=triangles,
                  bounds_xyz_metres=bounds, ao_radius=args.ao)
    (root / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(kit.meshes)} groups and {triangles} triangles in {root}")


if __name__ == "__main__":
    main()
