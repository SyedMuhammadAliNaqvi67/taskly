import pytest
from src.services.todo_service import TodoService


class TestTodoService:
    def test_add_valid_todo(self):
        """Test adding a valid todo item."""
        service = TodoService()
        
        todo = service.add_todo("Test description")
        
        assert len(service.get_all_todos()) == 1
        assert todo.id == 1
        assert todo.description == "Test description"
        assert todo.completed is False

    def test_add_todo_with_long_description_fails(self):
        """Test that adding a todo with a description longer than 500 chars fails."""
        service = TodoService()
        long_description = "x" * 501
        
        with pytest.raises(ValueError):
            service.add_todo(long_description)

    def test_add_todo_with_empty_description_fails(self):
        """Test that adding a todo with an empty description fails."""
        service = TodoService()
        
        with pytest.raises(ValueError):
            service.add_todo("")

    def test_add_multiple_todos_have_sequential_ids(self):
        """Test that multiple todos get sequential IDs."""
        service = TodoService()
        
        todo1 = service.add_todo("First todo")
        todo2 = service.add_todo("Second todo")
        
        assert todo1.id == 1
        assert todo2.id == 2
        assert len(service.get_all_todos()) == 2

    def test_add_todo_with_500_char_description_succeeds(self):
        """Test that adding a todo with exactly 500 chars succeeds."""
        service = TodoService()
        description = "x" * 500
        
        todo = service.add_todo(description)
        
        assert todo.description == description