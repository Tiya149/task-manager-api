from typing import Dict, List, Optional
from models.task_models import Task, TaskCreate, TaskUpdate, Priority, Status

class TaskService:
    """
    Service class to handle all task-related operations.
    Current implementation uses in-memory storage (Python dictionary).
    """
    def __init__(self):
        # Dictionary to store tasks with their ID as the key
        self._tasks: Dict[int, Task] = {}
        # Counter to generate unique IDs for each new task
        self._current_id = 1

    def create_task(self, task_data: TaskCreate) -> Task:
        """Creates a new task and adds it to our in-memory storage."""
        # Convert Pydantic model to dict and unpack it into the Task constructor
        new_task = Task(id=self._current_id, **task_data.model_dump())
        self._tasks[self._current_id] = new_task
        # Increment the counter for the next task
        self._current_id += 1
        return new_task

    def get_all_tasks(self, priority: Optional[Priority] = None, status: Optional[Status] = None) -> List[Task]:
        """Returns all stored tasks, with optional filters for priority and status."""
        tasks = list(self._tasks.values())
        
        # Apply filtering if criteria are provided
        if priority:
            tasks = [t for t in tasks if t.priority == priority]
        if status:
            tasks = [t for t in tasks if t.status == status]
            
        return tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieves a single task by its unique ID."""
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, update_data: TaskUpdate) -> Optional[Task]:
        """Updates an existing task with new data provided in the request."""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        # Extract only the fields that were actually provided in the update request
        data = update_data.model_dump(exclude_unset=True)
        # Apply each updated field to the task object
        for key, value in data.items():
            setattr(task, key, value)
            
        return task

    def delete_task(self, task_id: int) -> bool:
        """Removes a task from storage by its ID. Returns True if successful."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

# Initialize a central service instance to be used across the app
# This acts as our 'database' for the duration of the server session
task_service = TaskService()
