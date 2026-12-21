from models.task import Task


class Project:
    all_projects = []

    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []  # one project has many tasks
        Project.all_projects.append(self)

    def add_task(self, task):
        self.tasks.append(task)

    @classmethod
    def find(cls, title):
        for project in cls.all_projects:
            if project.title == title:
                return project
        return None

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"])
        for task_data in data["tasks"]:
            project.add_task(Task.from_dict(task_data))
        return project

    def __str__(self):
        return f"{self.title} (due {self.due_date})"