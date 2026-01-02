import io
import sys
from contextlib import redirect_stdout
from unittest.mock import patch
from src.cli.todo_cli import TodoCLI


class TestCLIIntegration:
    def test_add_command_adds_todo(self):
        """Test that the add command correctly adds a todo item."""
        cli = TodoCLI()

        # Mock user input for the add command
        with patch('builtins.input', side_effect=['add "Test todo"', 'quit']):
            cli.process_command('add "Test todo"')

        # Check that the todo was added
        todos = cli.service.get_all_todos()
        assert len(todos) == 1
        assert todos[0].description == "Test todo"

    def test_add_command_with_empty_description_shows_error(self):
        """Test that the add command shows an error for empty descriptions."""
        cli = TodoCLI()

        # Capture output to verify error message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('add')

        output = f.getvalue()
        assert "Error: Description cannot be empty" in output

    def test_add_command_with_long_description_shows_error(self):
        """Test that the add command shows an error for descriptions that are too long."""
        cli = TodoCLI()
        long_description = "x" * 501

        # Capture output to verify error message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command(f'add "{long_description}"')

        output = f.getvalue()
        assert "Error: Description exceeds 500 characters" in output

    def test_list_command_shows_empty_list_message(self):
        """Test that the list command shows appropriate message when no todos exist."""
        cli = TodoCLI()

        # Capture output to verify message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('list')

        output = f.getvalue()
        assert "No todos available" in output

    def test_list_command_shows_todos_with_status(self):
        """Test that the list command shows todos with their status."""
        cli = TodoCLI()

        # Add some todos
        cli.service.add_todo("First todo")
        cli.service.add_todo("Second todo")

        # Mark one as completed
        cli.service.update_todo_status(1, True)

        # Capture output to verify list
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('list')

        output = f.getvalue()
        assert "1. [x] First todo" in output
        assert "2. [ ] Second todo" in output

    def test_complete_command_marks_todo_as_completed(self):
        """Test that the complete command marks a todo as completed."""
        cli = TodoCLI()

        # Add a todo
        cli.service.add_todo("Test todo")

        # Capture output to verify confirmation
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('complete 1')

        output = f.getvalue()
        assert "Marked as completed: Test todo" in output
        assert cli.service.get_all_todos()[0].completed is True

    def test_incomplete_command_marks_todo_as_incomplete(self):
        """Test that the incomplete command marks a todo as incomplete."""
        cli = TodoCLI()

        # Add a todo and mark it as completed
        cli.service.add_todo("Test todo")
        cli.service.update_todo_status(1, True)

        # Capture output to verify confirmation
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('incomplete 1')

        output = f.getvalue()
        assert "Marked as incomplete: Test todo" in output
        assert cli.service.get_all_todos()[0].completed is False

    def test_complete_command_with_invalid_index_shows_error(self):
        """Test that the complete command shows an error for invalid indices."""
        cli = TodoCLI()

        # Capture output to verify error message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('complete 999')

        output = f.getvalue()
        assert "Error: Invalid todo index" in output

    def test_incomplete_command_with_invalid_index_shows_error(self):
        """Test that the incomplete command shows an error for invalid indices."""
        cli = TodoCLI()

        # Capture output to verify error message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('incomplete 999')

        output = f.getvalue()
        assert "Error: Invalid todo index" in output

    def test_delete_command_removes_todo(self):
        """Test that the delete command removes a todo."""
        cli = TodoCLI()

        # Add a todo
        cli.service.add_todo("Test todo")

        # Capture output to verify confirmation
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('delete 1')

        output = f.getvalue()
        assert "Deleted: Test todo" in output
        assert len(cli.service.get_all_todos()) == 0

    def test_delete_command_with_invalid_index_shows_error(self):
        """Test that the delete command shows an error for invalid indices."""
        cli = TodoCLI()

        # Capture output to verify error message
        f = io.StringIO()
        with redirect_stdout(f):
            cli.process_command('delete 999')

        output = f.getvalue()
        assert "Error: Invalid todo index" in output