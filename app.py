from flask import Flask, render_template, request, redirect, url_for
import json
from pathlib import Path
from datetime import date

app = Flask(__name__)
DATA_FILE = Path(__file__).with_name("agenda_data.json")
REMINDER_FILE = Path(__file__).with_name("reminder_state.json")


def load_data():
    if DATA_FILE.exists():
        with DATA_FILE.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    return {"tasks": []}


def save_data(data):
    with DATA_FILE.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)


def load_reminder_state():
    if REMINDER_FILE.exists():
        with REMINDER_FILE.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    return {"last_date": None}


def save_reminder_state(state):
    with REMINDER_FILE.open("w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, ensure_ascii=False)


def get_today():
    return date.today().isoformat()


def build_summary(data):
    tasks = data.get("tasks", [])
    completed_steps = []
    completed_tasks = []

    for task in tasks:
        for step in task.get("steps", []):
            if step.get("done", False):
                completed_steps.append({
                    "task_id": task.get("id"),
                    "step_id": step.get("id"),
                    "task_title": task.get("title", "Sem título"),
                    "step_title": step.get("title", "Sem título"),
                })

        if task.get("completed", False):
            completed_tasks.append(task.get("title", "Sem título"))

    return completed_steps, completed_tasks


@app.route("/", methods=["GET", "POST"])
def index():
    data = load_data()
    reminder_state = load_reminder_state()
    today = get_today()
    if request.method == "POST":
        # criar novo afazer
        title = request.form.get("title", "").strip()
        if title:
            task = {
                "id": len(data.get("tasks", [])) + 1,
                "title": title,
                "description": request.form.get("description", "").strip(),
                "due_date": request.form.get("due_date", "").strip(),
                "priority": request.form.get("priority", "medium"),
                "completed": False,
                "created_at": today,
                "steps": [],
            }
            data.setdefault("tasks", []).append(task)
            save_data(data)

    tasks = data.get("tasks", [])
    # ordenação opcional
    sort = request.args.get("sort", "")
    if sort == "due":
        keyfn = lambda t: t.get("due_date") or "9999-12-31"
    elif sort == "priority":
        order = {"high": 0, "medium": 1, "low": 2}
        keyfn = lambda t: order.get(t.get("priority", "medium"), 1)
    else:
        keyfn = None

    if keyfn:
        tasks = sorted(tasks, key=keyfn)

    pending = [t for t in tasks if not t.get("completed", False)]
    completed = [t for t in tasks if t.get("completed", False)]
    completed_steps, completed_tasks = build_summary(data)

    if reminder_state.get("last_date") != today:
        reminder_state["last_date"] = today
        save_reminder_state(reminder_state)

    return render_template(
        "index.html",
        pending=pending,
        completed=completed,
        completed_steps=completed_steps,
        completed_tasks=completed_tasks,
        today=today,
    )


@app.route("/task/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    data = load_data()
    tasks = data.get("tasks", [])
    data["tasks"] = [t for t in tasks if t.get("id") != task_id]
    save_data(data)
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/edit", methods=["POST"])
def edit_task(task_id):
    data = load_data()
    title = request.form.get("edit_title", "").strip()
    description = request.form.get("edit_description", "").strip()
    due_date = request.form.get("edit_due_date", "").strip()
    priority = request.form.get("edit_priority", "medium")

    for task in data.get("tasks", []):
        if task.get("id") == task_id:
            if title:
                task["title"] = title
            task["description"] = description
            task["due_date"] = due_date
            task["priority"] = priority
            break

    save_data(data)
    return redirect(url_for("index"))


@app.route("/step/<int:task_id>/<int:step_id>/delete", methods=["POST"])
def delete_step(task_id, step_id):
    data = load_data()
    for task in data.get("tasks", []):
        if task.get("id") == task_id:
            steps = task.get("steps", [])
            task["steps"] = [s for s in steps if s.get("id") != step_id]
            break
    save_data(data)
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/step", methods=["POST"])
def add_step(task_id):
    data = load_data()
    title = request.form.get("step_title", "").strip()
    if title:
        for task in data.get("tasks", []):
            if task.get("id") == task_id:
                task.setdefault("steps", []).append({"id": len(task.get("steps", [])) + 1, "title": title, "done": False})
                break
        save_data(data)
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    data = load_data()
    for task in data.get("tasks", []):
        if task.get("id") == task_id:
            task["completed"] = not task.get("completed", False)
            break
    save_data(data)
    return redirect(url_for("index"))


@app.route("/step/<int:task_id>/<int:step_id>/toggle", methods=["POST"])
def toggle_step(task_id, step_id):
    data = load_data()
    for task in data.get("tasks", []):
        if task.get("id") == task_id:
            for step in task.get("steps", []):
                if step.get("id") == step_id:
                    step["done"] = not step.get("done", False)
                    break
            break
    save_data(data)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
