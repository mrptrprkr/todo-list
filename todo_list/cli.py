import argparse
from todo_list.core import add_task, list_tasks, mark_done


def main():
    parser = argparse.ArgumentParser(
        prog="todo",
        description="Simple CLI To-Do List"
    )
    subparsers = parser.add_subparsers(dest="command")

    # add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("task", type=str, help="Task description")

    # list command
    subparsers.add_parser("list", help="List all tasks")

    # done command
    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("index", type=int, help="Task index (0-based)")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.task)
        print(f"✅ Added task: {args.task}")
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks):
                status = "✔" if task["done"] else "✗"
                print(f"{i}. [{status}] {task['task']}")
    elif args.command == "done":
        if mark_done(args.index):
            print(f"✅ Marked task {args.index} as done.")
        else:
            print(f"❌ Invalid task index: {args.index}")
    else:
        parser.print_help()
