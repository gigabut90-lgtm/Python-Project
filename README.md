# Project Management CLI Tool

A command-line tool for managing users, their projects, and the tasks in each
project. Data is saved in a JSON file, so it is still there next time you run it.

## Setup

You need Python 3 and Pipenv.

1. Clone the repository and go into its folder:

   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. Install Pipenv, if you don't have it:

   ```bash
   pip install pipenv
   ```

3. Install the packages:

   ```bash
   pipenv install --dev
   ```

## Running the commands

Run every command from the folder that contains `main.py`. Use quotes around
values that contain spaces.

| Command | What it does | Options |
|---|---|---|
| `add-user` | Add a user | `--name`, `--email` |
| `list-users` | Show all users | none |
| `add-project` | Add a project to a user | `--user`, `--title`, `--due-date`, `--description` (optional) |
| `list-projects` | Show all projects | none |
| `add-task` | Add a task to a project | `--project`, `--title`, `--assigned-to` |
| `list-tasks` | Show all tasks and their IDs | none |
| `complete-task` | Mark a task as complete | `--id` |

### Example

```bash
pipenv run python main.py add-user --name "Amina" --email "amina@example.com"
pipenv run python main.py add-project --user "Amina" --title "Website" --due-date 2027-01-15
pipenv run python main.py add-task --project "Website" --title "Design homepage" --assigned-to "Amina"
pipenv run python main.py list-tasks
pipenv run python main.py complete-task --id 1
```

To see help:

```bash
pipenv run python main.py --help
pipenv run python main.py add-user --help
```

## Features

- Each user can have many projects, and each project can have many tasks
- Users, projects and tasks are saved to `data/data.json`
- Clear messages for problems such as an unknown user or an invalid email
- A damaged data file is reported and not overwritten
- Lists are shown as tables using `rich`
- Commands and errors are recorded in `app.log`

## Running the tests

```bash
pipenv run pytest
```

## Project structure

```
main.py       CLI commands
models/       User, Project and Task classes
utils/        saving, loading and printing tables
data/         JSON data file
tests/        pytest tests
```

## Known issues

- Users, projects and tasks can't be edited or deleted yet
- Names and titles are case-sensitive, so `amina` will not find `Amina`
- Two projects can't have the same title, even if they belong to different users
- Due dates are not checked, so any text is accepted
- Emails are only checked for an `@`
# Python-Project
