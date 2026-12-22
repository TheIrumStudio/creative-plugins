# WebGL Cinematic

![An eclipse over a rippling sea, one frame of the included Meridian scene](assets/preview.jpg)

Render a WebGL or Three.js canvas to a silent H.264 MP4, one frame at a time. Claude wires your scene to a fixed clock, sets the camera cuts, runs the render on your machine and checks the finished file.

## What you need

- Node.js 20 or newer
- FFmpeg with libx264, and ffprobe, on your PATH
- A browser with WebGL 2

There are no npm packages to install for the renderer or the included scene.

## Try it

> Render the included Meridian at 1280×720, 30 fps for 8 seconds. Verify 240 frames with ffprobe and deliver the silent MP4 and three stills.

> Render a quick 640×360 draft of Meridian at 12 fps so I can check the camera cuts before the full take.

> Adapt my local Three.js scene to createScene(canvas). Test a one-second clip at 24 fps before rendering the full sequence.

You can also start it by name with `/webgl-cinematic:webgl-cinematic`.

## What it runs and where your files go

- `render.mjs` starts a web server on 127.0.0.1 for one render. It serves the capture page, the scene module you chose and a small timeline helper, and nothing else.
- You open the printed local link in your browser. The page sends each frame to that local server, which passes it to FFmpeg.
- The video and three JPEG stills go to a new folder under `out/`.
- The plugin has no hooks, MCP servers, accounts or telemetry, and it uploads nothing.

The scene module runs as code in your browser, so use scenes you trust. Adapting your own Three.js scene uses the copy of esbuild already in your project.

## Limits

The video has no sound. Only the canvas is captured, so HTML overlays are left out. Rendering can take longer than the finished clip.

## License

Free for [noncommercial use](LICENSE). Commercial use needs a separate written agreement in advance; see [COMMERCIAL.md](COMMERCIAL.md).

## Support

Open an issue at [webgl-cinematic/issues](https://github.com/TheIrumStudio/webgl-cinematic/issues) or write to support@theirumstudio.com. Please leave private models and business details out of public issues.
