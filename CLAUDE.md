# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

```powershell
python todo.py add "Your task here"
python todo.py list
python todo.py done <id>
```

## Architecture

Two-file structure:

- **`todo.py`** — CLI entry point. Uses `argparse` with three subcommands (`add`, `list`, `done`). Each subcommand maps to a function (`add_task`, `list_tasks`, `mark_done`) that delegates all file I/O to `storage.py`.
- **`storage.py`** — Handles reading and writing `tasks.json`. Exports `load_tasks()` and `save_tasks(tasks)`.

## Task schema

Tasks are stored in `tasks.json` as a JSON array:

```json
[{"id": 1, "task": "...", "done": false}]
```

IDs are stable integers assigned at creation (`max existing id + 1`) and never reassigned.
