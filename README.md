# RLM (Reasoning Language Model)

![RLM Demo](media/rlm.png)

RLM is a project leveraging Deno, Python, and Bun to run and monitor Reasoning Language Models. The core runtime is powered by Deno, while Python provides a convenient wrapper (`fast_rlm.py`), and Bun powers an interactive TUI log viewer.

By default, the agents use `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`.

## Prerequisites

- **Deno**: Core TypeScript runtime.
- **Bun**: Powers the TUI log viewer.
- **Python 3.10+**: For `fast_rlm.py` wrapper.

## Setup

Activate the environment before running commands:

```bash
cd /media/tm23/NewVolume/rlm
source .venv/bin/activate
export PATH="$HOME/.deno/bin:$HOME/.bun/bin:$PATH"
```

Ensure your `.env` file is set up with:
```env
RLM_MODEL_API_KEY=your_api_key
RLM_MODEL_BASE_URL=your_base_url
```

## Usage

### Using Deno

Run a task via Deno subagent:
```bash
deno task subagent
```

Run the counting-r test:
```bash
deno task test_counting_r
```

### Using Python

Access the agent directly from Python using the fast wrapper:
```bash
python3 -c "import fast_rlm; print(fast_rlm.run('What is 2+2?'))"
```

### Viewing Logs

View logs via the Deno CLI tree viewer:
```bash
./viewlog logs/run_*.jsonl --tree
```

Or use the interactive TUI viewer (Bun):
```bash
cd tui_log_viewer && bun run src/index.tsx ../logs/run_*.jsonl
```
