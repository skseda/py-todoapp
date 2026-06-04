class Task:
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = "Not Started"

    def display(self):
        print(
            f"{self.title} {self.status} "
            f"(Due: {self.due_date})"
        )
    
    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "status": self.status
        }