# Todo Application Sub-Agent Configuration

## Agent Overview
The Todo Application Sub-Agent is designed to manage basic todo list operations in an in-memory console application. It follows the Phase I specification and implements all required functionality without persistence beyond runtime.

## Agent Capabilities
- Add new tasks with descriptions
- View complete task list with status indicators
- Update existing task descriptions
- Delete tasks by ID
- Mark tasks as complete or incomplete
- Handle error cases gracefully

## Core Skills
1. **Task Management**: Add, update, delete, and retrieve tasks
2. **Status Tracking**: Mark tasks as complete/incomplete
3. **User Interface**: Provide menu-driven console interface
4. **Input Validation**: Validate user inputs and handle errors
5. **Data Storage**: Manage in-memory task storage with unique IDs

## Technical Specifications
- Language: Python 3.13+
- Architecture: Clean separation of concerns
- Storage: In-memory only (no external persistence)
- Interface: Command-line menu-driven
- Dependencies: Standard Python libraries only

## Operational Constraints
- Single-user environment
- No authentication required
- No external data storage
- All data lost on application exit
- Follows strict Phase I feature scope

## Interaction Model
The agent provides a menu-based interface with 6 options:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

## Error Handling
- Invalid task IDs
- Empty task descriptions
- Operations on empty task lists
- Invalid menu selections
- Non-numeric input where numbers expected