from task import task
def delete_task():
    n = int(input("Task number: "))
    task.pop(n-1)