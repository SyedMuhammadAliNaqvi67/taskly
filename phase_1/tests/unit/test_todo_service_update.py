import pytest
from src.services.todo_service import TodoService


class TestTodoServiceUpdate:
    def test_update_todo_status_to_completed(self):
        """Test updating a todo's status to completed."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        
        result = service.update_todo_status(todo.id, True)
        
        assert result is True
        assert todo.completed is True

    def test_update_todo_status_to_incomplete(self):
        """Test updating a todo's status to incomplete."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        # First mark as completed
        service.update_todo_status(todo.id, True)
        
        result = service.update_todo_status(todo.id, False)
        
        assert result is True
        assert todo.completed is False

    def test_update_nonexistent_todo_status(self):
        """Test updating the status of a non-existent todo."""
        service = TodoService()
        
        result = service.update_todo_status(999, True)
        
        assert result is False

    def test_update_status_of_deleted_todo(self):
        """Test updating the status of a deleted todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        # Delete the todo
        service.delete_todo(todo.id)
        
        result = service.update_todo_status(todo.id, True)
        
        assert result is False