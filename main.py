from fastapi import FastAPI
from routes.task_routes import router as task_router

# Initialize the FastAPI application with custom metadata
app = FastAPI(
    title="Tiya's Task Manager API",
    description="""
    A professional, clean, and beginner-friendly Task Management API. 
    Built with FastAPI, this service allows you to create, track, and manage your daily tasks with ease.
    
    ### Key Features:
    * **Full CRUD**: Create, Read, Update, and Delete tasks.
    * **In-Memory Storage**: Instant setup without needing a database.
    * **Validation**: Automatic data validation using Pydantic.
    * **Filtering**: Advanced filtering by task priority and status.
    """,
    version="1.1.0",
    contact={
        "name": "Tiya Kukar",
        "url": "https://github.com/tiyakukar",
        "email": "tiya@example.com",
    },
    license_info={
        "name": "MIT License",
    }
)

# Root endpoint with a friendly welcome and API overview
@app.get("/", tags=["Root"])
async def welcome_root():
    """
    Friendly welcome message and API index.
    """
    return {
        "message": "Welcome to Tiya's Task Manager API!",
        "status": "online",
        "documentation": "/docs",
        "available_endpoints": {
            "tasks": {
                "list_all": "/tasks",
                "create": "/tasks (POST)",
                "get_by_id": "/tasks/{id}",
                "update": "/tasks/{id} (PUT)",
                "delete": "/tasks/{id} (DELETE)"
            }
        },
        "developer": "Tiya Kukar",
        "note": "This is a demonstration API built with clean architecture and FastAPI."
    }

# Register the task routes with the main application
app.include_router(task_router)

if __name__ == "__main__":
    import uvicorn
    # Start the server locally on port 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
