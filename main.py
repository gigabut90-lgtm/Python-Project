import argparse
import logging

from models.project import Project
from models.task import Task
from models.user import User
from utils.helpers import print_table
from utils.storage import load_data, save_data


def add_user(args):
    if User.find(args.name):
        print("That user already exists.")
        return
    user = User(args.name, args.email)
    save_data()
    print(f"Added user: {user}")


def list_users(args):
    rows = []
    for user in User.all_users:
        rows.append([user.name, user.email])
    print_table("Users", ["Name", "Email"], rows)


def add_project(args):
    user = User.find(args.user)
    if user is None:
        print("User not found.")
        return
    if Project.find(args.title):
        print("That project already exists.")
        return
    project = Project(args.title, args.description, args.due_date)
    user.add_project(project)
    save_data()
    print(f"Added project: {project}")


def list_projects(args):
    rows = []
    for user in User.all_users:
        for project in user.projects:
            rows.append([project.title, project.description, project.due_date, user.name])
    print_table("Projects", ["Title", "Description", "Due date", "User"], rows)


def add_task(args):
    project = Project.find(args.project)
    if project is None:
        print("Project not found.")
        return
    if User.find(args.assigned_to) is None:
        print("User not found.")
        return
    task = Task(args.title, args.assigned_to)
    project.add_task(task)
    save_data()
    print(f"Added task: {task}")


def list_tasks(args):
    rows = []
    for project in Project.all_projects:
        for task in project.tasks:
            rows.append([str(task.id), task.title, task.status, task.assigned_to, project.title])
    print_table("Tasks", ["ID", "Title", "Status", "Assigned to", "Project"], rows)


def complete_task(args):
    task = Task.find(args.id)
    if task is None:
        print("Task not found.")
        return
    task.complete()
    save_data()
    print(f"Completed task: {task}")


def build_parser():
    parser = argparse.ArgumentParser(description="The project management tool")
    commands = parser.add_subparsers(dest="command", required=True)

    command = commands.add_parser("add-user", help="Add a user")
    command.add_argument("--name", required=True)
    command.add_argument("--email", required=True)
    command.set_defaults(func=add_user)

    command = commands.add_parser("list-users", help="Show all  the users")
    command.set_defaults(func=list_users)

    command = commands.add_parser("add-project", help="Add a project to  user")
    command.add_argument("--user", required=True)
    command.add_argument("--title", required=True)
    command.add_argument("--description", default="")
    command.add_argument("--due-date", required=True)
    command.set_defaults(func=add_project)

    command = commands.add_parser("list-projects", help="Show all projects")
    command.set_defaults(func=list_projects)

    command = commands.add_parser("add-task", help="Add a task to  project")
    command.add_argument("--project", required=True)
    command.add_argument("--title", required=True)
    command.add_argument("--assigned-to", required=True)
    command.set_defaults(func=add_task)

    command = commands.add_parser("list-tasks", help="Show all tasks")
    command.set_defaults(func=list_tasks)

    command = commands.add_parser("complete-task", help="Mark  task as complete")
    command.add_argument("--id", type=int, required=True)
    command.set_defaults(func=complete_task)

    return parser


def main():
    logging.basicConfig(filename="app.log", level=logging.INFO)
    args = build_parser().parse_args()
    logging.info("Running command: %s", args.command)
    try:
        load_data()
        args.func(args)
    except ValueError as error:
        logging.error(error)
        print(f"Error: {error}")


if __name__ == "__main__":
    main()