import pytest
from datetime import datetime
from src.models.todo_item import TodoItem


class TestTodoItem:
    def test_create_valid_todo_item(self):
        """Test creating a valid todo item."""
        todo = TodoItem(id=1, description="Test description")
        
        assert todo.id == 1
        assert todo.description == "Test description"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)

    def test_create_todo_item_with_long_description_fails(self):
        """Test that creating a todo item with a description longer than 500 chars fails."""
        long_description = "x" * 501
        
        with pytest.raises(ValueError):
            TodoItem(id=1, description=long_description)

    def test_create_todo_item_with_empty_description_fails(self):
        """Test that creating a todo item with an empty description fails."""
        with pytest.raises(ValueError):
            TodoItem(id=1, description="")

    def test_create_todo_item_with_500_char_description_succeeds(self):
        """Test that creating a todo item with exactly 500 chars succeeds."""
        description = "x" * 500
        todo = TodoItem(id=1, description=description)
        
        assert todo.description == description

    def test_create_todo_item_with_1_char_description_succeeds(self):
        """Test that creating a todo item with exactly 1 char succeeds."""
        todo = TodoItem(id=1, description="x")
        
        assert todo.description == "x"