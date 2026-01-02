import sys
from typing import List
from src.services.todo_service import TodoService
from src.lib.utils import validate_description_length, validate_todo_index


class TodoCLI:
    """
    Main CLI interface and command processing for the todo application.
    """
    def __init__(self):
        self.service = TodoService()
        self.running = True

    def run(self):
        """
        Main loop that keeps the application running and processes commands.
        """
        print("Welcome to the CLI Todo App! Type 'help' for available commands or 'quit' to exit.")
        
        while self.running:
            try:
                user_input = input("> ").strip()
                if not user_input:
                    continue
                
                self.process_command(user_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def process_command(self, command: str):
        """
        Process the user command and execute the appropriate action.
        """
        parts = command.split(' ', 1)
        cmd = parts[0].lower()
        
        if cmd == 'add':
            if len(parts) < 2:
                print("Error: Description cannot be empty")
                return
            self.handle_add(parts[1])
        elif cmd == 'list':
            self.handle_list()
        elif cmd == 'complete':
            if len(parts) < 2:
                print("Error: Please provide the todo index to complete")
                return
            self.handle_complete(parts[1])
        elif cmd == 'incomplete':
            if len(parts) < 2:
                print("Error: Please provide the todo index to mark as incomplete")
                return
            self.handle_incomplete(parts[1])
        elif cmd == 'delete':
            if len(parts) < 2:
                print("Error: Please provide the todo index to delete")
                return
            self.handle_delete(parts[1])
        elif cmd in ['quit', 'exit']:
            self.handle_quit()
        elif cmd == 'help':
            self.handle_help()
        else:
            print(f"Error: Unknown command '{cmd}'. Type 'help' for available commands.")

    def handle_add(self, description: str):
        """
        Handle the add command to add a new todo item.
        """
        # Remove surrounding quotes if present
        if (description.startswith('"') and description.endswith('"')) or \
           (description.startswith("'") and description.endswith("'")):
            description = description[1:-1]
        
        try:
            # Validate description length
            if not validate_description_length(description):
                print("Error: Description exceeds 500 characters")
                return
            
            todo = self.service.add_todo(description)
            print(f"Added: {todo.description}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_list(self):
        """
        Handle the list command to display all todo items.
        """
        todos = self.service.get_all_todos()
        
        if not todos:
            print("No todos available")
            return
        
        for i, todo in enumerate(todos, 1):
            status = "x" if todo.completed else " "
            print(f"{i}. [{status}] {todo.description}")

    def handle_complete(self, index_str: str):
        """
        Handle the complete command to mark a todo as completed.
        """
        try:
            index = int(index_str) - 1  # Convert to 0-based index
        except ValueError:
            print("Error: Invalid todo index")
            return
        
        if not validate_todo_index(index, len(self.service.get_all_todos())):
            print("Error: Invalid todo index")
            return
        
        todo = self.service.get_todo_by_index(index)
        if todo:
            self.service.update_todo_status(todo.id, True)
            print(f"Marked as completed: {todo.description}")
        else:
            print("Error: Invalid todo index")

    def handle_incomplete(self, index_str: str):
        """
        Handle the incomplete command to mark a todo as incomplete.
        """
        try:
            index = int(index_str) - 1  # Convert to 0-based index
        except ValueError:
            print("Error: Invalid todo index")
            return
        
        if not validate_todo_index(index, len(self.service.get_all_todos())):
            print("Error: Invalid todo index")
            return
        
        todo = self.service.get_todo_by_index(index)
        if todo:
            self.service.update_todo_status(todo.id, False)
            print(f"Marked as incomplete: {todo.description}")
        else:
            print("Error: Invalid todo index")

    def handle_delete(self, index_str: str):
        """
        Handle the delete command to remove a todo item.
        """
        try:
            index = int(index_str) - 1  # Convert to 0-based index
        except ValueError:
            print("Error: Invalid todo index")
            return
        
        if not validate_todo_index(index, len(self.service.get_all_todos())):
            print("Error: Invalid todo index")
            return
        
        todo = self.service.get_todo_by_index(index)
        if todo:
            self.service.delete_todo(todo.id)
            print(f"Deleted: {todo.description}")
        else:
            print("Error: Invalid todo index")

    def handle_quit(self):
        """
        Handle the quit command to exit the application.
        """
        print("Goodbye!")
        self.running = False

    def handle_help(self):
        """
        Handle the help command to display available commands.
        """
        help_text = """
Available commands:
  add "description"    - Add a new todo item (max 500 characters)
  list               - Display all todo items with their completion status
  complete <index>   - Mark a todo item as completed (use index from list)
  incomplete <index> - Mark a todo item as incomplete
  delete <index>     - Remove a todo item (use index from list)
  quit/exit          - Exit the application
  help               - Show this help message
        """
        print(help_text.strip())


def main():
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()