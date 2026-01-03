# Phase I Todo Application

This is the Phase I implementation of the "Evolution of Todo" project. It is an in-memory Python console application with basic todo functionality for a single user.

## Features

1. **Add Task**: Add new tasks with descriptions
2. **View Task List**: See all tasks with their completion status
3. **Update Task**: Modify existing task descriptions
4. **Delete Task**: Remove tasks by ID
5. **Mark Task Complete/Incomplete**: Track task progress

## How to Run

To run the application, execute the following command from the project directory:

```bash
python src/main.py
```

## Usage

The application presents a menu-driven interface:

```
--- Todo Application ---
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
------------------------
```

Follow the on-screen prompts to interact with the application.

## Error Handling

The application handles the following error cases:
- Invalid task IDs
- Empty task descriptions
- Operations on empty task lists
- Invalid menu selections

## Technical Details

- **Data Storage**: In-memory only (no persistence beyond runtime)
- **Architecture**: Clean separation of concerns (Task, TaskManager, CLIInterface)
- **Language**: Python 3.13+
- **No external dependencies**: Uses only standard Python libraries

## Directory Structure

- `src/`: Contains all source code files
  - `main.py`: Main application entry point with menu loop
  - `task.py`: Task data model
  - `task_manager.py`: In-memory task storage and operations
  - `cli_interface.py`: User interface and input handling
- `test_functionality.py`: Test script to verify functionality
- `test_main.py`: Test script for main application startup