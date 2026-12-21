from models.project import Project


class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Email must contain @.")
        self._email = value

    def __str__(self):
        return f"{self.name} ({self.email})"


class User(Person):
    all_users = []

    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []  # one user has many projects
        User.all_users.append(self)

    def add_project(self, project):
        self.projects.append(project)

    @classmethod
    def find(cls, name):
        for user in cls.all_users:
            if user.name == name:
                return user
        return None

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": [project.to_dict() for project in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"])
        for project_data in data["projects"]:
            user.add_project(Project.from_dict(project_data))
        return user