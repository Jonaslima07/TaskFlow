from app.schemas import Task

tasks = []
next_id = 1


def create_task(title: str):
    global next_id

    task = Task(
        id=next_id,
        title=title,
        completed=False
    )

    tasks.append(task)
    next_id += 1

    return task


def get_tasks():
    return tasks


def toggle_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            task.completed = not task.completed
            return task

    return None


def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return True

    return False


def clear_tasks():
    global next_id

    tasks.clear()
    next_id = 1