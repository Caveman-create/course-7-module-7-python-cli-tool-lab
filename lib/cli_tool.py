# cli_tool.py

import argparse

if __package__:
    from .models import Task, User
else:
    from models import Task, User

# Global dictionary to store users and their tasks
users = {"Alice": User("Alice")}
users["Alice"].tasks.append(Task("Write unit tests"))

def add_task(args):
    user = users.get(args.user)
    if user is None:
        user = User(args.user)
        users[args.user] = user
    user.add_task(Task(args.title))

def complete_task(args):
    user = users.get(args.user)
    if user is None:
        print("❌ User not found.")
        return

    task = user.get_task_by_title(args.title)
    if task is None:
        print("❌ Task not found.")
        return

    task.complete()


def list_tasks(args):
    user = users.get(args.user)
    if user is None:
        print("❌ User not found.")
        return

    for task in user.tasks:
        status = "✅" if task.completed else "⏳"
        print(f"{status} {task.title}")

# CLI entry point
def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Subparser for adding tasks
    add_parser = subparsers.add_parser("add-task", help="Add a task for a user")
    add_parser.add_argument("user")
    add_parser.add_argument("title")
    add_parser.set_defaults(func=add_task)

    # Subparser for listing tasks
    list_parser = subparsers.add_parser("list-tasks", help="List a user's tasks")
    list_parser.add_argument("user")
    list_parser.set_defaults(func=list_tasks)

    # Subparser for completing tasks
    complete_parser = subparsers.add_parser("complete-task", help="Complete a user's task")
    complete_parser.add_argument("user")
    complete_parser.add_argument("title")
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    if args.command:
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
