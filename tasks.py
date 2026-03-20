from memory import db_add_task, db_get_tasks, db_complete_task

def add_task(task):
    db_add_task(task)

def get_tasks():
    return db_get_tasks()

def complete_task(task_name):
    return db_complete_task(task_name)