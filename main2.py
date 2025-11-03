from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Step 1: Create a Pydantic model (for data validation)
class Todo(BaseModel):
    id: int
    task: str
    completed: bool = False

# Step 2: In-memory database (a Python list for now)
todos = []

# Step 3: Create routes

@app.get("/")
def home():
    return {"message": "Welcome to the To-Do API"}

# Get all todos
@app.get("/todos")
def get_todos():
    return todos

# Get a specific todo by id
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# Add a new todo
@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo added successfully", "todo": todo}

# Update a todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {"message": "Todo updated", "todo": updated_todo}
    raise HTTPException(status_code=404, detail="Todo not found")

# Delete a todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")
