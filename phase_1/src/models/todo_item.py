from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TodoItem:
    """
    Represents a todo item with properties including ID, description,
    status (completed/incomplete), and creation timestamp.
    """
    id: int
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if not (1 <= len(self.description) <= 500):
            raise ValueError("Description must be between 1 and 500 characters")