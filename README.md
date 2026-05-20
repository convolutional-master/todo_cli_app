# todo_cli_app

A lightweight command-line to-do list manager written in Python. No external dependencies — just the standard library.

## Features

- Add tasks from the terminal
- List all tasks with their status
- Mark tasks as done
- Tasks are saved to a local JSON file and persist between sessions
- Each task gets a unique UUID so IDs never clash or repeat

## Usage

```bash
# Add a task
python todo.py add "Buy milk"

# List all tasks
python todo.py list

# Mark a task as done (copy the UUID from the list output)
python todo.py done <task-uuid>
```

### Example session

```
$ python todo.py add "Buy milk"
Added task 438d3f7f-3be6-41d1-9e95-be3c8501de13: Buy milk

$ python todo.py add "Walk the dog"
Added task 7c9e6679-7425-40de-944b-e07fc1f90ae7: Walk the dog

$ python todo.py list
[ ] 438d3f7f-3be6-41d1-9e95-be3c8501de13. Buy milk
[ ] 7c9e6679-7425-40de-944b-e07fc1f90ae7. Walk the dog

$ python todo.py done 438d3f7f-3be6-41d1-9e95-be3c8501de13
Marked task 438d3f7f-3be6-41d1-9e95-be3c8501de13 as done: Buy milk

$ python todo.py list
[x] 438d3f7f-3be6-41d1-9e95-be3c8501de13. Buy milk
[ ] 7c9e6679-7425-40de-944b-e07fc1f90ae7. Walk the dog
```

## Project Structure

```
todo_cli_app/
├── todo.py        # CLI entry point (argparse + task logic)
├── storage.py     # Loads and saves tasks to tasks.json
├── test_storage.py # Unit tests for storage module
└── tasks.json     # Auto-created on first run
```

## Running Tests

```bash
python -m pytest test_storage.py -v
```

## Requirements

Python 3.6 or higher. No third-party packages required.
