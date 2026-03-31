from fastapi import APIRouter, HTTPException, Query, status
from typing import List, Optional, Dict, Any
from models.task_models import Task, TaskCreate, TaskUpdate, Priority, Status
from services.task_service import task_service

# Define the router with specialized tags for Swagger documentation
router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_new_task(task_data: TaskCreate) -> Dict[str, Any]:
    """
    Creates a new task and stores it.
    Expects title, optional description, priority, and status.
    """
    task = task_service.create_task(task_data)
    return {
        "status": "success",
        "message": "Task created successfully",
        "data": task
    }

@router.get("/")
async def list_tasks(
    priority: Optional[Priority] = Query(None, description="Filter results by priority"),
    status: Optional[Status] = Query(None, description="Filter results by status")
) -> Dict[str, Any]:
    """
    Retrieves a list of all tasks. 
    Can be filtered by priority (low, medium, high) and status (pending, completed).
    """
    tasks = task_service.get_all_tasks(priority, status)
    return {
        "status": "success",
        "count": len(tasks),
        "data": tasks
    }

@router.get("/{task_id}")
async def get_task_details(task_id: int) -> Dict[str, Any]:
    """
    Retrieves detailed information about a specific task by its ID.
    """
    task = task_service.get_task_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Task with ID {task_id} not found"
        )
    return {
        "status": "success",
        "data": task
    }

@router.put("/{task_id}")
async def update_existing_task(task_id: int, update_data: TaskUpdate) -> Dict[str, Any]:
    """
    Updates an existing task's fields. Only provided fields will be updated.
    """
    task = task_service.update_task(task_id, update_data)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Task with ID {task_id} not found"
        )
    return {
        "status": "success",
        "message": "Task updated successfully",
        "data": task
    }

@router.delete("/{task_id}")
async def delete_existing_task(task_id: int) -> Dict[str, Any]:
    """
    Permanently deletes a task from the system.
    """
    success = task_service.delete_task(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Task with ID {task_id} not found"
        )
    return {
        "status": "success",
        "message": "Task deleted successfully"
    }
