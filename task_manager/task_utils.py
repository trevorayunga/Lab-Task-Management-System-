from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        return False
    if not validate_task_description(description):
        return False
    if not validate_due_date(due_date):
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or isinstance(index, bool):
        print("Error: Task index must be an integer.")
        return False
    if len(tasks) == 0 or index < 0 or index >= len(tasks):
        print("Error: Invalid task index.")
        return False

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return pending_tasks

    print("Pending Tasks:")
    for i, task in enumerate(pending_tasks, start=1):
        print(
            f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})"
        )
    return pending_tasks


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        print("Progress: 0.0% (0/0 tasks completed)")
        return 0
    completed_tasks = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_tasks / len(tasks)) * 100
    print(f"Progress: {progress:.1f}% ({completed_tasks}/{len(tasks)} tasks completed)")
    return progress