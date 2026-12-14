from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        print("Error: Task title must be a string.")
        return False
    if len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        print("Error: Task description must be a string.")
        return False
    if len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        print("Error: Due date must be a string.")
        return False
    if len(due_date.strip()) == 0:
        print("Error: Due date cannot be empty.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Invalid due date format. Use YYYY-MM-DD.")
        return False