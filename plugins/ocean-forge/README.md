# Ocean Forge

![The included research vessel sailing through a cold sea](assets/preview.jpg)

Build a Three.js ocean scene that opens as one offline HTML file, with FFT waves, ship motion, spray and wake. Use the included research vessel or fit your own static boat model to the waterline.

## What you need

- Node.js 20 or newer and npm (the project targets Node.js 22)
- A browser with WebGL 2

## Try it

> Build a dusk sailing scene with the included Haemu 07. Set waves to 0.8 and wake to 0.6. Test the waterline and return an offline HTML file.

> Build the ocean in storm weather and tell me which keys switch the camera and the light.

> Inspect ferry.glb before embedding. The bow points toward -Z and the ship is 42 m long. Check the draft from the side. Keep the HTML private.

You can also start it by name with `/ocean-forge:ocean-forge`.

## What it runs and where your files go

- Claude copies the scene project into your work folder, then runs `npm ci` there. That downloads two packages and their dependencies from the public npm registry, at the versions in the included lockfile: three 0.180.0 and esbuild 0.28.2.
- The build and test scripts read the model you choose and write one HTML file to `dist/` or `custom/`.
- The finished page works offline. The plugin has no hooks, MCP servers, accounts or telemetry, and it uploads nothing.

The HTML contains your entire model, including its metadata. Share it only if you are happy to share the model.

## Limits

Models must be static, untextured, Y-up GLB files with opaque materials. The on-screen controls are labelled in Korean. Ship motion is a visual approximation, not a hydrodynamic or navigation tool. Storm weather includes lightning flashes unless reduced motion is on.

## License

Free for [noncommercial use](LICENSE). Commercial use needs a separate written agreement in advance; see [COMMERCIAL.md](COMMERCIAL.md). Three.js is MIT licensed; its notice is included.

## Support

Open an issue at [ocean-forge/issues](https://github.com/TheIrumStudio/ocean-forge/issues) or write to support@theirumstudio.com. Please leave private models and business details out of public issues.
