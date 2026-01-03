from task import Task


class TaskManager:
    """
    Manages tasks in memory with functionality to add, retrieve, update, and delete tasks.
    """
    def __init__(self):
        """
        Initialize the TaskManager with an empty list of tasks and ID counter.
        """
        self.tasks = []
        self.next_id = 1

    def add_task(self, description):
        """
        Add a new task with the given description.

        Args:
            description (str): Description of the task to add

        Returns:
            Task: The newly created task
        """
        task = Task(self.next_id, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self):
        """
        Get all tasks in the system.

        Returns:
            list: List of all Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id):
        """
        Get a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, new_description):
        """
        Update the description of an existing task.

        Args:
            task_id (int): ID of the task to update
            new_description (str): New description for the task

        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.description = new_description
            return True
        return False

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id):
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark complete

        Returns:
            bool: True if the task was marked complete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_task_incomplete(self, task_id):
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark incomplete

        Returns:
            bool: True if the task was marked incomplete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False