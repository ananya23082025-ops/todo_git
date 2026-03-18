from task import task
def view_tasks():
    for i, t in enumerate(task):
        print(i+1, t)