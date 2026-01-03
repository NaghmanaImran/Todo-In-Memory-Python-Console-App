class Task:
    """
    Represents a task in the todo application.
    """
    def __init__(self, task_id, description):
        """
        Initialize a Task with ID, description, and completion status.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
        """
        self.id = task_id
        self.description = description
        self.completed = False

    def __str__(self):
        """
        String representation of the task for display purposes.
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.description}"