from pathlib import Path
import json

TODO_FILE = Path.home() / ".todo_list.json"


def load_tasks():
    if not TODO_FILE.exists():
        return []
    return json.loads(TODO_FILE.read_text())


def save_tasks(tasks):
    TODO_FILE.write_text(json.dumps(tasks, indent=2))


def add_task(task: str):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)


def list_tasks():
    tasks = load_tasks()
    return tasks


def mark_done(index: int):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        return True
    return False
