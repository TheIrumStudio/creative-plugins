# Design recipes

Use a JSON object containing `materials` and `groups`. Material values are six hex digits in sRGB without a leading hash. Each unique group name maps to an array of parts. One group becomes one named Blender mesh with its origin at the world origin. Dimensions are metres. XYZ positions use Blender's Z-up coordinates. GLB uses Y up.

```json
{
  "materials": {"iron":"284558", "gold":"e5a334"},
  "groups": {
    "Platform": [
      {"shape":"box", "args":[[0,0,0.1],[4,2,0.2],0.15], "material":"iron"},
      {"shape":"beam", "args":[[-1.5,0,0.2],[-1.5,0,1.4],0.1,0.06],
       "material":"gold", "repeat":[4,[1,0,0]]}
    ]
  }
}
```

| Shape | Positional arguments inside args |
| --- | --- |
| box | centre, full XYZ dimensions, horizontal corner cut (zero for square corners) |
| beam | start, end, radius at start, radius at end |
| ring | centre, major radius, tube radius, normal axis (0 X, 1 Y, 2 Z) |
| ellipsoid | centre, XYZ radii |
| loft | one array containing successive closed profile rings |

Positions and offsets are arrays of three numbers. A beam has 32 sides. Optional repeat takes count including the original (1–256), then XYZ displacement per copy. The platform example places four posts at X = −1.5, −0.5, 0.5 and 1.5.

For lofts, use at least two rings of equal size and at least three distinct points per ring. Order each horizontal ring counterclockwise from above, bottom ring first. Align the starting corner across rings and omit the duplicate end point. See [the pylon](../assets/beacon.json). Nonplanar caps or self-intersecting profiles can triangulate unexpectedly.

## Beyond the JSON format

In [the Python kit](../scripts/meshkit.py), use mat to register named colours and roughness. Add geometry with loft, box, pole, post, line, ball, donut, cable or rail. Call finish once per assembly. It creates one object and clears the position, face and material buffers. Use the same coordinate system across assemblies because the occlusion pass evaluates the raw vertices together.

The Haemu example uses ordered stations along +X and Z = 0 as the waterline. The vertices carry an approximate occlusion multiplier computed with short visibility rays. GLB viewers can multiply base colours by COLOR_0. In Blender the attribute is named Occlusion and the default material shows the base colour. No UV unwrap, collisions, rigging, booleans or manufacturing checks are performed.
