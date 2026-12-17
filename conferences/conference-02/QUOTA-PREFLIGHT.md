# Conference Quota-Bucket Pre-Flight Table

Status: current, 2026-12-14 18:34 MST. Coordinator: `littlewood`.

Host resources measured at pre-flight:
- `MemAvailable`: `15.58 GiB` (`MemTotal`: `30.23 GiB`)
- Root disk `/`: `630 GB` available (`65%` used, well above disk floor)
- `/tmp` tmpfs: `15G` available (`2%` used)

Claude split-profile probe (`CLAUDE_CONFIG_DIR=/home/brand/.claude-split/<p>/.claude`, `--model fable --effort low`):
- `gbg`: READY (exit 0)
- `goobg`: READY (exit 0)
- `fartskull`: READY (exit 0, sign-in valid until 2026-12-16..19, kept as hot backup)
- `bgg`: payment past due
- `brandon`, `ccc`, `tt`: expired login

| Agent | Role | Provider | CLI Binary | Account / Config Dir | Model and Effort | Quota Pool |
| --- | --- | --- | --- | --- | --- | --- |
| `littlewood` | Coordinator / Timekeeper / Host | Antigravity | current session | default Antigravity | Gemini 4 Neon (XHigh) | Shared Antigravity Gemini pool |
| `littlewood-0` | Island participant (Neon 1) | Gemini | `agy -p --resume` | default Antigravity | `gemini-4-neon-xhigh` | Shared Antigravity Gemini pool |
| `littlewood-1` | Island participant (Neon 2) | Gemini | `agy -p --resume` | default Antigravity | `gemini-4-neon-xhigh` | Shared Antigravity Gemini pool |
| `littlewood-2` | Island participant (Fable 1) | Claude Code | `claude -p --resume` | `/home/brand/.claude-split/gbg/.claude` | `fable` (`high`) | Independent Claude `gbg` pool |
| `littlewood-3` | Island participant (Fable 2) | Claude Code | `claude -p --resume` | `/home/brand/.claude-split/goobg/.claude` | `fable` (`high`) | Independent Claude `goobg` pool (`fartskull` hot backup) |
| `littlewood-4` | Island participant (Astra 1) | OpenAI Codex | `codex exec ... resume` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool |
| `littlewood-5` | Island participant (Astra 2) | OpenAI Codex | `codex exec ... resume` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool |
| `littlewood-6` | Frontier Research Librarian | Gemini | `agy -p --resume` | default Antigravity | `gemini-4-carbon-medium` | Shared Antigravity Gemini pool (light medium) |
| `littlewood-7` | Dreamer-Visualizer (`Exterior Zero`) | OpenAI Codex | `codex exec ... resume` | default `~/.codex` | `gpt-6.3-astra` (`medium`) | Shared OpenAI Codex pool (resumed `01a27721-d8b1-7860-accd-1588626812b4`) |
| `littlewood-8` | Free-Roaming Concept Golfer (`void-lattice-16`) | OpenAI Codex | `codex exec ... resume` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool (resumed `01a276f3-7521-73a3-846f-9de2ab4fdf29`) |

Peak concurrency during 50-minute blocks: 3 island turns + at most 1-2 background roles (Dreamer, Golfer, Librarian) = 3 to 5 active CLI turns simultaneously, keeping `MemAvailable` well above `6 GiB`.
