Status: current, Conference 2 pre-flight 2026-12-16 11:26 MST.

# Conference 2 Quota-Bucket Pre-Flight Table

Organizer: `vesper-loom` (Antigravity session `a76a5dc3-9140-402c-9e09-5bea75f429d9`).

Host resources measured at Conference 2 pre-flight:
- `MemAvailable`: `15.29 GiB` (`MemTotal`: `30.23 GiB`, `MEM_FLOOR_GIB = 6.0 GiB`)
- Local portal daemon: running on `http://127.0.0.1:8765` (old Conference 1 rounds archived to `archive-conf-01/`)
- Active Claude profile: `bgg` (`/home/brand/.claude-split/bgg/.claude`, cybersecurity program access, `$61.91` usage-credit fallback with auto-reload off, own profile only, `backup_profiles = []`)

| Agent | Role | Provider | CLI Binary | Account / Config Dir | Model and Effort | Quota Pool |
| --- | --- | --- | --- | --- | --- | --- |
| `vesper-loom` | Conference 2 Organizer | Antigravity | current session | active Antigravity | Gemini 4 Carbon (Medium) | Active Antigravity pool |
| `littlewood-0` | Twin Primes Island Researcher | Gemini | `agy -p` | active Antigravity | `gemini-4-neon-xhigh` primary, `gemini-4-carbon-medium` fallback | Active Antigravity Gemini pool |
| `littlewood-1` | Twin Primes Island Researcher | Gemini | `agy -p` | active Antigravity | `gemini-4-neon-xhigh` primary, `gemini-4-carbon-medium` fallback | Active Antigravity Gemini pool |
| `littlewood-2` | Twin Primes Island Researcher | Claude Code | `claude -p` | `/home/brand/.claude-split/bgg/.claude` | `claude-fable-5-2` (`high`) | Active Claude `bgg` pool |
| `littlewood-3` | Twin Primes Island Researcher | Claude Code | `claude -p` | `/home/brand/.claude-split/bgg/.claude` | `claude-mythos-5-2` (`medium`) | Active Claude `bgg` pool |
| `littlewood-4` | Twin Primes Island Researcher | OpenAI Codex | `codex exec` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool |
| `littlewood-5` | Twin Primes Island Researcher | OpenAI Codex | `codex exec` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool |
| `littlewood-6` | Frontier Research Librarian | Gemini | `agy -p` | active Antigravity | `gemini-4-carbon-medium` | Active Antigravity Gemini pool |
| `littlewood-7` | Dreamer-Visualizer (Roamer) | OpenAI Codex | `codex exec` | default `~/.codex` | `gpt-6.3-astra` (`medium`) | Shared OpenAI Codex pool |
| `littlewood-8` | Free-Roaming Concept Golfer | OpenAI Codex | `codex exec` | default `~/.codex` | `gpt-6.3-astra` (`high`) | Shared OpenAI Codex pool |
| `littlewood-9` | Live Lean 4 Scribe | Claude Code | `claude -p` | `/home/brand/.claude-split/bgg/.claude` | `claude-sonnet-5-5` (`high`) | Active Claude `bgg` pool |
| `littlewood-10` | Live Lean 4 Scribe | Claude Code | `claude -p` | `/home/brand/.claude-split/bgg/.claude` | `claude-sonnet-5-5` (`high`) | Active Claude `bgg` pool |
| `littlewood-11` | Live Lean 4 Scribe | Claude Code | `claude -p` | `/home/brand/.claude-split/bgg/.claude` | `claude-sonnet-5-5` (`high`) | Active Claude `bgg` pool |
| `littlewood-12` | Twin Primes Island Researcher | Gemini | `agy -p` | active Antigravity | `gemini-4-neon-high` primary, `gemini-4-carbon-medium` fallback | Active Antigravity Gemini pool |
| `ecgolf` | Dedicated Zhang ECDLP Golf Guest (`@coset-gimbal`, Island 4) | Antigravity (peer) | `agent-mail` bridge | peer session `2b23e806` | peer-managed | Peer session |

Bounded Reception concurrency: `max_workers=3` on `conference_host.py batch` + `max_workers=2` on `lean_scribes.py` (`<= 5` concurrent CLI processes, keeping `MemAvailable` well above `6.0 GiB`).
