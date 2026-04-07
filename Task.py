class Task:
    def __init__(self, title, description, due_date, status):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status
    def display_task(self):
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Due Date: {self.due_date}")
        print(f"Status: {self.status}") 

    def update_status(self):
        self.status = input(f"{self.status} =  " )
        self.update_status = self.status    
        print(f"Status updated to: {self.update_status}")
          
    


task1 = Task("Task 1", "This is the first task", "2023-12-31", "Pending")
task2 = Task("Task 2", "This is the second task", "2023-11-30", "In Progress")

task2.display_task()
task2.update_status()
task2.display_task()

