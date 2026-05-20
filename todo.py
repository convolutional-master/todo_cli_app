import argparse
import uuid

from storage import load_tasks, save_tasks


def add_task(text):
    tasks = load_tasks()
    new_id = str(uuid.uuid4())
    tasks.append({"id": new_id, "task": text, "done": False})
    save_tasks(tasks)
    print(f"Added task {new_id}: {text}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"Your task\"")
        return
    for t in tasks:
        status = "x" if t["done"] else " "
        print(f"[{status}] {t['id']}. {t['task']}")


def mark_done(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            if t["done"]:
                print(f"Task {task_id} is already marked done.")
            else:
                t["done"] = True
                save_tasks(tasks)
                print(f"Marked task {task_id} as done: {t['task']}")
            return
    print(f"No task found with id {task_id}.")


def main():
    parser = argparse.ArgumentParser(description="CLI To-Do List")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("text", help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=str, help="Task ID to mark as done")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.text)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        mark_done(args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
