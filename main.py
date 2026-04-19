class TaskTimeoutManager:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task_id, timeout):
        self.tasks[task_id] = timeout

    def remove_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]

    def check_timeout(self, task_id):
        if task_id in self.tasks:
            return self.tasks[task_id]
        return None

    def update_timeout(self, task_id, new_timeout):
        if task_id in self.tasks:
            self.tasks[task_id] = new_timeout

    def get_all_tasks(self):
        return self.tasks

    def is_timeout(self, task_id):
        if task_id in self.tasks:
            return self.tasks[task_id] == 0
        return False

    def decrement_timeout(self, task_id):
        if task_id in self.tasks:
            self.tasks[task_id] -= 1

class Task:
    def __init__(self, task_id, timeout):
        self.task_id = task_id
        self.timeout = timeout

    def run(self):
        print(f"Task {self.task_id} is running")

def main():
    task_manager = TaskTimeoutManager()
    task1 = Task(1, 10)
    task2 = Task(2, 5)
    task_manager.add_task(task1.task_id, task1.timeout)
    task_manager.add_task(task2.task_id, task2.timeout)
    print(task_manager.get_all_tasks())
    task_manager.decrement_timeout(task1.task_id)
    print(task_manager.check_timeout(task1.task_id))
    task_manager.remove_task(task2.task_id)
    print(task_manager.get_all_tasks())
    task_manager.update_timeout(task1.task_id, 15)
    print(task_manager.get_all_tasks())
    task_manager.decrement_timeout(task1.task_id)
    print(task_manager.check_timeout(task1.task_id))
    if task_manager.is_timeout(task1.task_id):
        print(f"Task {task1.task_id} timed out")
    else:
        print(f"Task {task1.task_id} is still running")
    task1.run()

if __name__ == "__main__":
    main()