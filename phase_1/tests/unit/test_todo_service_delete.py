import pytest
from src.services.todo_service import TodoService


class TestTodoServiceDelete:
    def test_delete_existing_todo(self):
        """Test deleting an existing todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        
        result = service.delete_todo(todo.id)
        
        assert result is True
        assert len(service.get_all_todos()) == 0

    def test_delete_nonexistent_todo(self):
        """Test deleting a non-existent todo."""
        service = TodoService()
        
        result = service.delete_todo(999)
        
        assert result is False

    def test_delete_todo_removes_correct_item(self):
        """Test that deleting a todo removes the correct item."""
        service = TodoService()
        first_todo = service.add_todo("First todo")
        second_todo = service.add_todo("Second todo")
        third_todo = service.add_todo("Third todo")
        
        # Delete the second todo
        result = service.delete_todo(second_todo.id)
        
        assert result is True
        todos = service.get_all_todos()
        assert len(todos) == 2
        assert todos[0].id == first_todo.id
        assert todos[1].id == third_todo.id

    def test_delete_todo_with_valid_id_after_deletion(self):
        """Test that after deletion, IDs remain consistent."""
        service = TodoService()
        first_todo = service.add_todo("First todo")
        second_todo = service.add_todo("Second todo")
        
        # Delete the first todo
        service.delete_todo(first_todo.id)
        
        # Add another todo - it should get the next available ID
        third_todo = service.add_todo("Third todo")
        assert third_todo.id == 3