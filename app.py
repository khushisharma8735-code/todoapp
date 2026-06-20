from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory temporary data store representing deep-space tasks
todos = [
    {
        "id": 1,
        "task": "Calibrate anti-matter containment shields",
        "done": False
    },
    {
        "id": 2,
        "task": "Harvest stellar energy near Proxima Centauri",
        "done": True
    },
    {
        "id": 3,
        "task": "Adjust micro-thruster propellant on Capsule 7",
        "done": False
    },
    {
        "id": 4,
        "task": "Perform zero-g navigation alignment checks",
        "done": False
    }
]

# Simple counter for generating unique incrementing IDs
id_counter = len(todos)

@app.route("/")
def index():
    """
    Read: Render the main interactive dashboard passing the list of tasks.
    """
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add():
    """
    Create: Grab text input from the form, assign a unique incrementing ID,
    set a default completion status of False, and append to the list.
    """
    global id_counter
    task_content = request.form.get("task", "").strip()
    if task_content:
        id_counter += 1
        new_todo = {
            "id": id_counter,
            "task": task_content,
            "done": False
        }
        todos.append(new_todo)
    return redirect(url_for("index"))

@app.route("/update/<int:todo_id>")
def update(todo_id):
    """
    Update: Toggle completion status of the task matching todo_id.
    """
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = not todo["done"]
            break
    return redirect(url_for("index"))

@app.route("/delete/<int:todo_id>")
def delete(todo_id):
    """
    Delete: Filter out and remove the task matching todo_id.
    """
    global todos
    todos = [todo for todo in todos if todo["id"] != todo_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    # Start the Flask development server on port 5000 in debug mode
    app.run(debug=True, host="0.0.0.0", port=5000)
