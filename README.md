# Task Manager Backend

A simple Task Manager backend API built with FastAPI and Python following clean architecture.

## Structure

- `main.py`: Entry point for initializing the FastAPI application.
- `routes/task_routes.py`: Contains API endpoints and route definitions.
- `models/task_models.py`: Pydantic models for data validation and request/response schemas.
- `services/task_service.py`: Business logic and in-memory data storage management.

## Installation

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # MacOS/Linux
   # or
   venv\Scripts\activate  # Windows
   ```

2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```

## Running the Application

To run the API use the `uvicorn` command from the root directory:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Once the app is running, access the interactive API documentation (Swagger UI) at:
`http://127.0.0.1:8000/docs`

## Endpoints

- `POST /tasks`: Create a new task.
- `GET /tasks`: List all tasks (with optional filtering by priority and status).
- `GET /tasks/{id}`: Retrieve a specific task by ID.
- `PUT /tasks/{id}`: Update an existing task.
- `DELETE /tasks/{id}`: Delete a task.
