# Data Model: CLI Todo CRUD App

## Todo Item Entity

### Attributes
- **id**: Integer (auto-incrementing identifier for each todo item)
- **description**: String (text content, max 500 characters)
- **completed**: Boolean (status indicator - true for completed, false for incomplete)
- **created_at**: DateTime (timestamp when the todo was added)

### Validation Rules
- Description must be between 1 and 500 characters (inclusive)
- ID must be unique within the current session
- Completed status defaults to false when creating a new item

### State Transitions
- **Creation**: New todo item is created with `completed = false`
- **Update**: Todo item status can be changed from `false` to `true` or `true` to `false`
- **Deletion**: Todo item is removed from the collection

## In-Memory Data Structure

### Todo Collection
- **Type**: List/Array of Todo Item objects
- **Access Pattern**: Index-based (0 to n-1) for operations like update and delete
- **Constraints**: Maximum of 100 items per session (as per success criteria)