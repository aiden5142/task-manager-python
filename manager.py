#manager.py

class Manager:
    tasks = []
    def add_task(task):
        Manager.tasks.append(task)
    def remove_task(task):
        Manager.tasks.remove(task)
    def print_tasks():
        for task in Manager.tasks:
            print(task)
    def task_status():
