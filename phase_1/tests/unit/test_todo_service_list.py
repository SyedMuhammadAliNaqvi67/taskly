import pytest
from src.services.todo_service import TodoService


class TestTodoServiceList:
    def test_get_all_todos_empty_list(self):
        """Test getting all todos when the list is empty."""
        service = TodoService()
        
        todos = service.get_all_todos()
        
        assert len(todos) == 0

    def test_get_all_todos_with_items(self):
        """Test getting all todos when there are items in the list."""
        service = TodoService()
        
        service.add_todo("First todo")
        service.add_todo("Second todo")
        
        todos = service.get_all_todos()
        
        assert len(todos) == 2
        assert todos[0].description == "First todo"
        assert todos[1].description == "Second todo"

    def test_get_all_todos_returns_copy(self):
        """Test that get_all_todos returns a copy of the internal list."""
        service = TodoService()
        
        service.add_todo("First todo")
        original_list = service.get_all_todos()
        
        # Modify the returned list
        original_list.append("Fake todo")
        
        # The internal list should not be affected
        new_list = service.get_all_todos()
        assert len(new_list) == 1
        assert new_list[0].description == "First todo"