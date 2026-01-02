# Quickstart: CLI Todo CRUD App

## Running the Application

1. Ensure Python 3.11+ is installed on your system
2. Navigate to the project directory
3. Run the application:
   ```bash
   python -m src.cli.todo_cli
   ```

## Available Commands

Once the application is running, you can use the following commands:

- `add "your todo description"` - Add a new todo item (max 500 characters)
- `list` - Display all todo items with their completion status
- `complete <index>` - Mark a todo item as completed (use index from list)
- `incomplete <index>` - Mark a todo item as incomplete
- `delete <index>` - Remove a todo item (use index from list)
- `quit` or `exit` - Exit the application

## Example Usage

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

## Notes

- All data is stored in memory and will be lost when the application exits
- Maximum 100 todo items can be stored per session
- Descriptions are limited to 500 characters