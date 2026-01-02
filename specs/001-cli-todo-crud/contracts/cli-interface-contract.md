# CLI Interface Contract: Todo App

## Command Interface

### Add Command
- **Syntax**: `add "description"`
- **Input**: String description (1-500 characters)
- **Output**: Confirmation message
- **Error Cases**: 
  - Empty description: "Error: Description cannot be empty"
  - Description too long: "Error: Description exceeds 500 characters"

### List Command
- **Syntax**: `list`
- **Input**: None
- **Output**: Numbered list of todos with completion status
- **Error Cases**: 
  - No todos: "No todos available"

### Complete Command
- **Syntax**: `complete <index>`
- **Input**: Integer index (1 to number of todos)
- **Output**: Confirmation message
- **Error Cases**: 
  - Invalid index: "Error: Invalid todo index"

### Incomplete Command
- **Syntax**: `incomplete <index>`
- **Input**: Integer index (1 to number of todos)
- **Output**: Confirmation message
- **Error Cases**: 
  - Invalid index: "Error: Invalid todo index"

### Delete Command
- **Syntax**: `delete <index>`
- **Input**: Integer index (1 to number of todos)
- **Output**: Confirmation message
- **Error Cases**: 
  - Invalid index: "Error: Invalid todo index"

### Quit/Exit Command
- **Syntax**: `quit` or `exit`
- **Input**: None
- **Output**: Exit message
- **Error Cases**: None