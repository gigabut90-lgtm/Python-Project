class Task:
    all_tasks = []
    next_id = 1

    def __init__(self, title, assigned_to, status="pending", id=None):
        if id is None:  # a new task gets the next free ID
            id = Task.next_id
        self.id = id
        self.title = title
        self.assigned_to = assigned_to
        self.status = status
        Task.next_id = max(Task.next_id, id + 1)
        Task.all_tasks.append(self)

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in ["pending", "complete"]:
            raise ValueError("Status must be pending or complete.")
        self._status = value

    def complete(self):
        self.status = "complete"

    @classmethod
    def find(cls, id):
        for task in cls.all_tasks:
            if task.id == id:
                return task
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["assigned_to"], data["status"], data["id"])

    def __str__(self):
        return f"{self.id}. {self.title} ({self.status})"