import pytest
from src.services.todo_service import TodoService


class TestTodoServiceEdgeCases:
    def test_max_todos_limit(self):
        """Test behavior when adding many todos (testing the 100 item limit)."""
        service = TodoService()
        
        # Add 100 todos
        for i in range(100):
            service.add_todo(f"Todo {i}")
        
        todos = service.get_all_todos()
        assert len(todos) == 100
        
        # Verify IDs are sequential
        for i, todo in enumerate(todos, 1):
            assert todo.id == i

    def test_delete_all_todos_and_add_new_ones(self):
        """Test deleting all todos and then adding new ones."""
        service = TodoService()
        
        # Add some todos
        service.add_todo("First todo")
        service.add_todo("Second todo")
        
        # Delete all todos
        todos = service.get_all_todos()
        for todo in todos:
            service.delete_todo(todo.id)
        
        # Verify list is empty
        assert len(service.get_all_todos()) == 0
        
        # Add new todos and verify they get new IDs
        new_todo = service.add_todo("New todo")
        assert new_todo.id == 3  # IDs should continue from where they left off

    def test_update_status_of_deleted_todo(self):
        """Test updating status of a deleted todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        
        # Delete the todo
        service.delete_todo(todo.id)
        
        # Try to update its status
        result = service.update_todo_status(todo.id, True)
        assert result is False

    def test_get_todo_by_index_edge_cases(self):
        """Test getting todos by index with edge cases."""
        service = TodoService()
        service.add_todo("First todo")
        service.add_todo("Second todo")
        
        # Test valid indices
        assert service.get_todo_by_index(0) is not None
        assert service.get_todo_by_index(1) is not None
        
        # Test invalid indices
        assert service.get_todo_by_index(-1) is None
        assert service.get_todo_by_index(2) is None
        assert service.get_todo_by_index(999) is None

    def test_get_index_by_id_edge_cases(self):
        """Test getting index by ID with edge cases."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        
        # Test valid ID
        assert service.get_index_by_id(todo.id) == 0
        
        # Test invalid ID
        assert service.get_index_by_id(999) is None