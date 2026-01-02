from typing import List, Optional
from src.models.todo_item import TodoItem


class TodoService:
    """
    Business logic for todo operations with in-memory storage.
    """
    def __init__(self):
        self.todos: List[TodoItem] = []
        self._next_id = 1

    def add_todo(self, description: str) -> TodoItem:
        """
        Add a new todo item with the given description.
        """
        if not (1 <= len(description) <= 500):
            raise ValueError("Description must be between 1 and 500 characters")
        
        todo = TodoItem(
            id=self._next_id,
            description=description,
            completed=False
        )
        self.todos.append(todo)
        self._next_id += 1
        return todo

    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items.
        """
        return self.todos.copy()

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a todo item by its ID.
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def update_todo_status(self, todo_id: int, completed: bool) -> bool:
        """
        Update the completion status of a todo item.
        Returns True if the todo was found and updated, False otherwise.
        """
        for todo in self.todos:
            if todo.id == todo_id:
                todo.completed = completed
                return True
        return False

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by its ID.
        Returns True if the todo was found and deleted, False otherwise.
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False

    def get_todo_by_index(self, index: int) -> Optional[TodoItem]:
        """
        Get a todo item by its index in the list (0-based).
        """
        if 0 <= index < len(self.todos):
            return self.todos[index]
        return None

    def get_index_by_id(self, todo_id: int) -> Optional[int]:
        """
        Get the index of a todo item by its ID.
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                return i
        return None