# Agent Instructions

Before running any command in this project, always do the following first:

```bash
cd /media/tm23/NewVolume/rlm
source .venv/bin/activate
export PATH="$HOME/.deno/bin:$HOME/.bun/bin:$PATH"
```

Then proceed with the intended task.

## Environment

- **Deno** is used for the core TypeScript runtime.
- **Bun** is used for the TUI log viewer (`tui_log_viewer/`).
- **Python 3.10+** is used for the `fast_rlm.py` wrapper.
- The `.env` file at the project root holds `RLM_MODEL_API_KEY` and `RLM_MODEL_BASE_URL`.

## Quick Commands

```bash
# Run a task via Deno
deno task subagent

# Run the counting-r test
deno task test_counting_r

# View logs (Deno CLI)
./viewlog logs/run_*.jsonl --tree

# Interactive TUI log viewer (Bun)
cd tui_log_viewer && bun run src/index.tsx ../logs/run_*.jsonl

# Run via Python wrapper
python3 -c "import fast_rlm; print(fast_rlm.run('What is 2+2?'))"
```

## Model Configuration

Both `primary_agent` and `sub_agent` are set to:
```
nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free
```

Ensure `RLM_MODEL_API_KEY` is set in `.env` before running any LLM-dependent task.
