# Creative Plugins · The Irum Studio

[한국어](README.ko.md) · [MCP bundle](https://github.com/TheIrumStudio/creative-plugins/releases/download/v1.1.0/irum-creative-mcp.mcpb) · [License](LICENSE) · [Commercial use](COMMERCIAL.md) · [Gallery and prompts](https://theirumstudio.github.io/creative-plugins/) · [MCP Registry](https://registry.modelcontextprotocol.io/?q=irum-creative-mcp)

**Four plugins, five skills.** Build a ship in Blender, put it to sea, or make it the centerpiece of a particle gallery. Render a WebGL animation to a silent film.

<a href="https://github.com/TheIrumStudio/particle-studio"><img src="docs/particle-studio.jpg" alt="Particle Studio" width="24%"></a><a href="https://github.com/TheIrumStudio/ocean-forge"><img src="docs/ocean-forge.jpg" alt="Ocean Forge" width="24%"></a><a href="https://github.com/TheIrumStudio/webgl-cinematic"><img src="docs/webgl-cinematic.jpg" alt="WebGL Cinematic" width="24%"></a><a href="https://github.com/TheIrumStudio/blender-procedural"><img src="docs/blender-procedural.jpg" alt="Blender Procedural" width="24%"></a>

| Skill | Try this after installation |
|---|---|
| [particle-studio-site](https://github.com/TheIrumStudio/particle-studio#work-with-ai) | Create a local gallery using the built-in knot. Use copper particles in scene 5 and a three-second morph. Return Preview.html and check the silhouette at 1440 and 390 px. |
| [3d-effect-vfx](https://github.com/TheIrumStudio/particle-studio#work-with-ai) | Build the lotus effect in a local WebGL player. Pause at 2.83 s and check petal overlap from above and from the side. Return Studio.html. |
| [ocean-forge](https://github.com/TheIrumStudio/ocean-forge#work-with-ai) | Build a dusk sailing scene with the included Haemu 07. Set waves to 0.8 and wake to 0.6. Test the waterline and return an offline HTML file. |
| [webgl-cinematic](https://github.com/TheIrumStudio/webgl-cinematic#work-with-ai) | Render the included Meridian at 1280×720, 30 fps for 8 seconds. Verify 240 frames with ffprobe and deliver the silent MP4 and three stills. |
| [blender-procedural](https://github.com/TheIrumStudio/blender-procedural#work-with-ai) | Build the included Haemu research vessel in a fresh output directory. Deliver model.blend, model.glb and report.json. Check for eight mesh groups and 48,992 triangles. |

## Install one or more plugins

This is a publisher-run marketplace. Pick a client, register once and run the install lines for the plugins you want. Restart the client. Check each project for local dependencies and file formats.

### Claude Code

```sh
claude plugin marketplace add TheIrumStudio/creative-plugins
claude plugin install particle-studio@theirumstudio
claude plugin install ocean-forge@theirumstudio
claude plugin install webgl-cinematic@theirumstudio
claude plugin install blender-procedural@theirumstudio
```

### Codex CLI

```sh
codex plugin marketplace add TheIrumStudio/creative-plugins
codex plugin add particle-studio@theirumstudio
codex plugin add ocean-forge@theirumstudio
codex plugin add webgl-cinematic@theirumstudio
codex plugin add blender-procedural@theirumstudio
```

### GitHub Copilot CLI

```sh
copilot plugin marketplace add TheIrumStudio/creative-plugins
copilot plugin install particle-studio@theirumstudio
copilot plugin install ocean-forge@theirumstudio
copilot plugin install webgl-cinematic@theirumstudio
copilot plugin install blender-procedural@theirumstudio
```

### Google Antigravity · Gemini CLI · Cursor

Choose one command. Replace `ocean-forge` with any repository name in the list below. The original Gemini CLI is transitioning to [Antigravity](https://geminicli.com/).

```sh
agy plugin install https://github.com/TheIrumStudio/ocean-forge
gemini extensions install https://github.com/TheIrumStudio/ocean-forge --ref=v1.1.0
npx skills add TheIrumStudio/ocean-forge -a cursor
```

[particle-studio](https://github.com/TheIrumStudio/particle-studio) · [ocean-forge](https://github.com/TheIrumStudio/ocean-forge) · [webgl-cinematic](https://github.com/TheIrumStudio/webgl-cinematic) · [blender-procedural](https://github.com/TheIrumStudio/blender-procedural)

In Claude Code, try `/particle-studio:3d-effect-vfx`. In Codex, type `$3d-effect-vfx`. In other agents, name the skill and paste one of the tasks above. For manual installation, copy the full folder in `plugins/<plugin>/skills/<skill>/` into your project’s `.agents/skills/` or `.claude/skills/`.

## MCP · Irum Creative Skills

Optional read-only connector. Open the [MCPB file](https://github.com/TheIrumStudio/creative-plugins/releases/download/v1.1.0/irum-creative-mcp.mcpb) in a compatible desktop client, or use Node.js 20+ with the stdio configuration below after cloning this repository. Replace the path with your absolute path.

```json
{"mcpServers":{"irum-creative":{"command":"node","args":["/absolute/path/creative-plugins/connector/server.mjs"]}}}
```

Ask “Use find_creative_skill to find a wave workflow, then get_creative_brief for ocean-forge and give me the install command.” The connector reads only the bundled catalog. It never opens your models, installs packages, executes shell commands or sends requests to a server. The host assistant handles its own chat data.

## Terms

The studio’s original materials are [free for noncommercial use](LICENSE). Commercial work requires a [paid written agreement](COMMERCIAL.md) in advance. Each plugin includes its own terms and third-party notices. The catalog bundles version 1.1.0 of each plugin. · [support@theirumstudio.com](mailto:support@theirumstudio.com)

Commercial license inquiries and optional use registration: [theirumstudio.com/license](https://theirumstudio.com/license/en/)
