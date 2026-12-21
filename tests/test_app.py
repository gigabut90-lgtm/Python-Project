import pytest

from main import build_parser
from models.project import Project
from models.task import Task
from models.user import Person, User
from utils import storage


@pytest.fixture(autouse=True)
def use_test_file(tmp_path, monkeypatch):
    """Use a temporary file and empty lists, so your real data is safe."""
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "data.json")
    User.all_users.clear()
    Project.all_projects.clear()
    Task.all_tasks.clear()


def run(*words):
    """Run a command, like typing it in the terminal."""
    args = build_parser().parse_args(words)
    args.func(args)


def test_user_is_a_person():
    user = User("Amina", "amina@example.com")
    assert isinstance(user, Person)


def test_bad_email():
    with pytest.raises(ValueError):
        User("Amina", "no-at-sign")


def test_relationships():
    user = User("Amina", "amina@example.com")
    project = Project("Website", "My site", "2027-01-15")
    task = Task("Design", "Amina")
    user.add_project(project)
    project.add_task(task)
    assert user.projects == [project]
    assert project.tasks == [task]


def test_complete_task():
    task = Task("Design", "Amina")
    assert task.status == "pending"
    task.complete()
    assert task.status == "complete"


def test_task_ids_are_different():
    assert Task("Design", "Amina").id != Task("Write", "Amina").id


def test_save_and_load():
    User("Amina", "amina@example.com")
    storage.save_data()
    User.all_users.clear()
    storage.load_data()
    assert User.find("Amina").email == "amina@example.com"


def test_missing_file():
    storage.load_data()
    assert User.all_users == []


def test_damaged_file():
    storage.DATA_FILE.write_text("{oops")
    with pytest.raises(ValueError):
        storage.load_data()


def test_commands():
    run("add-user", "--name", "Amina", "--email", "amina@example.com")
    run("add-project", "--user", "Amina", "--title", "Website", "--due-date", "2027-01-15")
    run("add-task", "--project", "Website", "--title", "Design", "--assigned-to", "Amina")
    task = Project.find("Website").tasks[0]
    run("complete-task", "--id", str(task.id))
    assert task.status == "complete"


def test_user_not_found(capsys):
    run("add-project", "--user", "Nobody", "--title", "Website", "--due-date", "2027-01-15")
    assert "User not found" in capsys.readouterr().out
