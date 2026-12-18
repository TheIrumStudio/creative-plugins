# Creative Plugins · The Irum Studio

[English](README.md) · [MCP bundle](https://github.com/TheIrumStudio/creative-plugins/releases/download/v1.1.0/irum-creative-mcp.mcpb) · [License](LICENSE) · [Commercial use](COMMERCIAL.md) · [작품과 요청 예시](https://theirumstudio.github.io/creative-plugins/) · [MCP Registry](https://registry.modelcontextprotocol.io/?q=irum-creative-mcp)

**플러그인 4개, 스킬 5개.** Blender에서 만든 배를 바다에 띄우거나 입자 전시실에 올려 보세요. WebGL 애니메이션은 무음 영상으로 렌더링할 수 있습니다.

<a href="https://github.com/TheIrumStudio/particle-studio"><img src="docs/particle-studio.jpg" alt="Particle Studio" width="24%"></a><a href="https://github.com/TheIrumStudio/ocean-forge"><img src="docs/ocean-forge.jpg" alt="Ocean Forge" width="24%"></a><a href="https://github.com/TheIrumStudio/webgl-cinematic"><img src="docs/webgl-cinematic.jpg" alt="WebGL Cinematic" width="24%"></a><a href="https://github.com/TheIrumStudio/blender-procedural"><img src="docs/blender-procedural.jpg" alt="Blender Procedural" width="24%"></a>

| 스킬 | 설치 후 AI에게 보낼 요청 |
|---|---|
| [particle-studio-site](https://github.com/TheIrumStudio/particle-studio/blob/main/README.ko.md#ai에게-작업-맡기기) | 기본 매듭을 사용해 로컬 갤러리를 만들어 줘. 5번 장면은 구릿빛 입자로 바꾸고 전환을 3초로 맞춰. Preview.html을 만들고 1440px와 390px 폭에서 형태가 잘 보이는지 확인해 줘. |
| [3d-effect-vfx](https://github.com/TheIrumStudio/particle-studio/blob/main/README.ko.md#ai에게-작업-맡기기) | 연꽃 이펙트를 WebGL 플레이어로 만들어 줘. 2.83초에서 멈추고 위와 옆에서 꽃잎 겹침을 확인한 뒤 Studio.html을 전달해 줘. |
| [ocean-forge](https://github.com/TheIrumStudio/ocean-forge/blob/main/README.ko.md#ai에게-작업-맡기기) | 기본 조사선 해무 07로 노을 항해 장면을 만들어 줘. 파도는 0.8, 항적은 0.6으로 맞춰. 수면 위치를 확인하고 오프라인 HTML을 전달해 줘. |
| [webgl-cinematic](https://github.com/TheIrumStudio/webgl-cinematic/blob/main/README.ko.md#ai에게-작업-맡기기) | 기본 Meridian을 1280×720, 30fps로 8초간 렌더링해 줘. ffprobe로 240프레임인지 확인하고 무음 MP4와 검수 이미지 3장을 전달해 줘. |
| [blender-procedural](https://github.com/TheIrumStudio/blender-procedural/blob/main/README.ko.md#ai에게-작업-맡기기) | 기본 해무 조사선을 새 폴더에 생성해 줘. model.blend, model.glb, report.json을 전달하고 메시 그룹 8개와 삼각형 48,992개인지 확인해 줘. |

## 플러그인 설치

더 이룸 스튜디오가 운영하는 마켓플레이스입니다. 사용하는 도구에서 마켓플레이스를 한 번 추가하고 원하는 플러그인만 설치하세요. 도구를 다시 연 뒤 각 저장소에서 필요한 프로그램과 입력 형식을 확인하세요.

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

한 줄만 선택하세요. 다른 플러그인을 설치하려면 ocean-forge를 아래 저장소 이름으로 바꾸세요. Gemini CLI는 [Antigravity로 이전 중](https://geminicli.com/)입니다.

```sh
agy plugin install https://github.com/TheIrumStudio/ocean-forge
gemini extensions install https://github.com/TheIrumStudio/ocean-forge --ref=v1.1.0
npx skills add TheIrumStudio/ocean-forge -a cursor
```

[particle-studio](https://github.com/TheIrumStudio/particle-studio) · [ocean-forge](https://github.com/TheIrumStudio/ocean-forge) · [webgl-cinematic](https://github.com/TheIrumStudio/webgl-cinematic) · [blender-procedural](https://github.com/TheIrumStudio/blender-procedural)

Claude Code에서는 `/particle-studio:3d-effect-vfx`, Codex에서는 `$3d-effect-vfx`를 입력하세요. 다른 AI에는 스킬 이름과 위 표의 요청문을 붙여 넣으세요. 수동 설치 시 `plugins/<plugin>/skills/<skill>/` 폴더 전체를 프로젝트의 `.agents/skills/` 또는 `.claude/skills/` 안에 복사하세요.

## MCP · Irum Creative Skills

선택형 읽기 전용 커넥터입니다. 지원되는 데스크톱 앱에서 [MCPB 파일](https://github.com/TheIrumStudio/creative-plugins/releases/download/v1.1.0/irum-creative-mcp.mcpb)을 열거나, 이 저장소를 복제하고 Node.js 20 이상에서 아래 stdio 설정에 실제 절대 경로를 입력하세요.

```json
{"mcpServers":{"irum-creative":{"command":"node","args":["/absolute/path/creative-plugins/connector/server.mjs"]}}}
```

“find_creative_skill로 파도 스킬을 찾고 get_creative_brief로 ocean-forge의 설치 명령과 작업 예시를 알려 줘.” 커넥터는 동봉된 목록만 읽습니다. 모델 열기, 설치, 명령 실행, 외부 전송은 하지 않습니다. 대화 데이터에는 사용하는 AI 서비스의 정책이 적용됩니다.

## 이용 조건

스튜디오 원본은 [비영리 이용 무료](LICENSE)입니다. 영리 이용 전 [유료 서면 계약](COMMERCIAL.md)이 필요합니다. 각 플러그인에 별도 전문과 제3자 고지를 포함했습니다. 카탈로그는 플러그인별 1.1.0 버전을 담고 있습니다. · [support@theirumstudio.com](mailto:support@theirumstudio.com)

상업 이용 문의와 이용 등록(선택): [theirumstudio.com/license](https://theirumstudio.com/license/)
