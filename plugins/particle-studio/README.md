# Particle Studio

![A whale made of points of light in a dark hall](assets/preview.jpg)

Two skills for real-time graphics in the browser. One builds an interactive Three.js gallery where a point cloud morphs between sculptures, including your own GLB. The other designs procedural spell and impact effects with shaders, meshes and camera timing.

## What you need

- Node.js 20 or newer and npm
- A browser with WebGL 2
- Only for exporting effect videos: macOS, clang++, OpenGL and FFmpeg

## Try it

> Create a local gallery using the built-in knot. Use copper particles in scene 5 and a three-second morph. Return Preview.html and check the silhouette at 1440 and 390 px.

> Use my untextured sculpture.glb in scene 5. Check the file before embedding and keep all outputs local.

> Build the lotus effect in a local WebGL player. Pause at 2.83 s and check petal overlap from above and from the side. Return Studio.html.

You can also start them by name with `/particle-studio:particle-studio-site` and `/particle-studio:3d-effect-vfx`.

## What it runs and where your files go

- For the gallery, Claude copies the template into your work folder and runs `npm ci` there. That downloads two packages and their dependencies from the public npm registry, at the versions in the included lockfile: three 0.180.0 and esbuild 0.28.2.
- `npm start` serves the built page on 127.0.0.1. The scripts write HTML and scene data to your work folder.
- For effects, `render.sh` packs the shaders into one HTML player. Video export compiles the included C++ renderer on your machine and passes frames to FFmpeg.
- The plugin has no hooks, MCP servers, accounts or telemetry, and it uploads nothing.

Your original GLB stays on your machine, but anyone with a published build can read the points sampled from it. The template includes a Firebase hosting file; nothing is deployed unless you ask for it.

## Limits

Models must be static, untextured and uncompressed. The skill instructions, the portfolio template and the effect controls are written in Korean; Claude answers in your language. The effects are drawn by shader code. No image or video generation model is involved.

## License

Free for [noncommercial use](LICENSE). Commercial use needs a separate written agreement in advance; see [COMMERCIAL.md](COMMERCIAL.md). Three.js is MIT licensed; its notice is included.

## Support

Open an issue at [particle-studio/issues](https://github.com/TheIrumStudio/particle-studio/issues) or write to support@theirumstudio.com. Please leave private models and business details out of public issues.
