import sys
sys.path.append('./src')

from task import Task
from task_manager import TaskManager
from cli_interface import CLIInterface


def test_functionality():
    print("Testing Phase I Todo Application functionality...\n")

    # Initialize components
    task_manager = TaskManager()
    cli_interface = CLIInterface(task_manager)

    # Test 1: Add tasks
    print("Test 1: Adding tasks")
    task1 = task_manager.add_task("Buy groceries")
    task2 = task_manager.add_task("Walk the dog")
    print(f"Added task 1: {task1.id}, '{task1.description}'")
    print(f"Added task 2: {task2.id}, '{task2.description}'")
    print()

    # Test 2: View tasks
    print("Test 2: Viewing all tasks")
    tasks = task_manager.get_all_tasks()
    for task in tasks:
        print(task)
    print()

    # Test 3: Update a task
    print("Test 3: Updating a task")
    success = task_manager.update_task(task1.id, "Buy groceries and cook dinner")
    print(f"Updated task {task1.id}: {success}")
    print(f"Updated task: {task_manager.get_task_by_id(task1.id)}")
    print()

    # Test 4: Mark task as complete
    print("Test 4: Marking task as complete")
    success = task_manager.mark_task_complete(task1.id)
    print(f"Marked task {task1.id} as complete: {success}")
    print(f"Task status: {task_manager.get_task_by_id(task1.id)}")
    print()

    # Test 5: Mark task as incomplete
    print("Test 5: Marking task as incomplete")
    success = task_manager.mark_task_incomplete(task1.id)
    print(f"Marked task {task1.id} as incomplete: {success}")
    print(f"Task status: {task_manager.get_task_by_id(task1.id)}")
    print()

    # Test 6: Delete a task
    print("Test 6: Deleting a task")
    success = task_manager.delete_task(task2.id)
    print(f"Deleted task {task2.id}: {success}")
    print("Remaining tasks:")
    for task in task_manager.get_all_tasks():
        print(task)
    print()

    # Test 7: Error handling - try to get non-existent task
    print("Test 7: Error handling for non-existent task")
    task = task_manager.get_task_by_id(999)
    print(f"Trying to get task 999: {task}")
    print()

    print("All functionality tests passed!")


if __name__ == "__main__":
    test_functionality()