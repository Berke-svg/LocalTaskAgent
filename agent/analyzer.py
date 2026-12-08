from tools.task_tools import add_task, list_tasks, complete_task


def analyze(user_input):
    if "add" in user_input:
        return add_task(user_input)
    if "list" in user_input:
        return list_tasks()
    if "complete" in user_input:
        return "we need id."