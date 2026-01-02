# CLI Todo App

A command-line interface (CLI) application for managing todo items. The application runs in a constant loop, allowing users to perform CRUD operations on todo items without exiting and restarting.

## Features

- Add new todo items with descriptions
- View all existing todo items with their completion status
- Mark todo items as completed or incomplete
- Delete existing todo items
- Exit the application

## Requirements

- Python 3.11 or higher

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any): `pip install -e .`

## Usage

To run the application:

```bash
python -m src.cli.todo_cli
```

### Available Commands

- `add "your todo description"` - Add a new todo item (max 500 characters)
- `list` - Display all todo items with their completion status
- `complete <index>` - Mark a todo item as completed (use index from list)
- `incomplete <index>` - Mark a todo item as incomplete
- `delete <index>` - Remove a todo item (use index from list)
- `quit` or `exit` - Exit the application
- `help` - Show available commands

### Example Usage

```
> add "Buy groceries"
Added: Buy groceries

> add "Walk the dog"
Added: Walk the dog

> list
1. [ ] Buy groceries
2. [ ] Walk the dog

> complete 1
Marked as completed: Buy groceries

> list
1. [x] Buy groceries
2. [ ] Walk the dog

> quit
Goodbye!
```

## Architecture

The application follows a layered architecture:

- `src/models/` - Data models (e.g., TodoItem)
- `src/services/` - Business logic (e.g., TodoService)
- `src/cli/` - Command-line interface
- `src/lib/` - Utility functions
- `tests/` - Unit and integration tests

## Testing

To run the tests:

```bash
pytest
```

## Notes

- All data is stored in memory and will be lost when the application exits
- Maximum 100 todo items can be stored per session
- Descriptions are limited to 500 characters