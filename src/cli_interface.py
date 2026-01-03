from task_manager import TaskManager


class CLIInterface:
    """
    Handles user input/output operations and menu navigation for the todo application.
    """
    def __init__(self, task_manager):
        """
        Initialize the CLIInterface with a TaskManager instance.

        Args:
            task_manager (TaskManager): Instance of TaskManager to interact with
        """
        self.task_manager = task_manager

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n--- Todo Application ---")
        print("1. Add Task")
        print("2. View Task List")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("------------------------")

    def get_user_input(self, prompt):
        """
        Get input from the user with a given prompt.

        Args:
            prompt (str): Prompt to display to the user

        Returns:
            str: User input
        """
        return input(prompt)

    def display_message(self, message):
        """
        Display a message to the user.

        Args:
            message (str): Message to display
        """
        print(message)

    def handle_add_task(self):
        """
        Handle the add task workflow.
        """
        description = self.get_user_input("Enter task description: ")

        if self.is_empty_or_whitespace(description):
            self.display_message("Error: Task description cannot be empty or contain only whitespace.")
            return

        task = self.task_manager.add_task(description)
        self.display_message(f"Task added successfully with ID: {task.id}")

    def handle_view_tasks(self):
        """
        Handle viewing all tasks.
        """
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            self.display_message("No tasks available.")
            return

        print("\n--- Task List ---")
        for task in tasks:
            print(task)

    def handle_update_task(self):
        """
        Handle the update task workflow.
        """
        if not self._has_tasks():
            return

        try:
            task_id_input = self.get_user_input("Enter task ID to update: ")
            task_id = int(task_id_input)

            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                self.display_message(f"Error: Task with ID {task_id} not found.")
                return

            new_description = self.get_user_input("Enter new task description: ")

            if self.is_empty_or_whitespace(new_description):
                self.display_message("Error: Task description cannot be empty or contain only whitespace.")
                return

            self.task_manager.update_task(task_id, new_description)
            self.display_message(f"Task {task_id} updated successfully.")
        except ValueError:
            self.display_message("Error: Please enter a valid task ID (number).")

    def handle_delete_task(self):
        """
        Handle the delete task workflow.
        """
        if not self._has_tasks():
            return

        try:
            task_id_input = self.get_user_input("Enter task ID to delete: ")
            task_id = int(task_id_input)

            if self.task_manager.delete_task(task_id):
                self.display_message(f"Task {task_id} deleted successfully.")
            else:
                self.display_message(f"Error: Task with ID {task_id} not found.")
        except ValueError:
            self.display_message("Error: Please enter a valid task ID (number).")

    def handle_mark_task(self):
        """
        Handle marking a task as complete/incomplete.
        """
        if not self._has_tasks():
            return

        try:
            task_id_input = self.get_user_input("Enter task ID to mark: ")
            task_id = int(task_id_input)

            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                self.display_message(f"Error: Task with ID {task_id} not found.")
                return

            status_input = self.get_user_input("Enter status (complete/incomplete): ").lower()

            if status_input in ['complete', 'c', 'yes', 'y']:
                self.task_manager.mark_task_complete(task_id)
                self.display_message(f"Task {task_id} marked as complete.")
            elif status_input in ['incomplete', 'i', 'no', 'n']:
                self.task_manager.mark_task_incomplete(task_id)
                self.display_message(f"Task {task_id} marked as incomplete.")
            else:
                self.display_message("Error: Please enter 'complete' or 'incomplete'.")
        except ValueError:
            self.display_message("Error: Please enter a valid task ID (number).")

    def is_empty_or_whitespace(self, text):
        """
        Check if a string is empty or contains only whitespace.

        Args:
            text (str): Text to check

        Returns:
            bool: True if text is empty or contains only whitespace, False otherwise
        """
        return not text or text.isspace()

    def _has_tasks(self):
        """
        Check if there are any tasks in the system and display appropriate message if not.

        Returns:
            bool: True if there are tasks, False otherwise
        """
        if not self.task_manager.get_all_tasks():
            self.display_message("No tasks available.")
            return False
        return True