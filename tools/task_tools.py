from database import db

#add_task : اضافه کردن وظیفه 
#db.cursor.execute : run a SQL 
#VALUES (?): recieve value from user 
#INSERT INTO tasks(title): add new tasks into title 
#title, : set a real value into ?
def add_task(title):
    db.cursor.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )
    db.connection.commit()
    return ("Task added succcessfuly!")

#list_task :  نمایش وظایف 
#SELECT * FROM tasks : take all column
#execute() : run order
#fetchall() : receive results 
def list_tasks():
    db.cursor.execute(
        "SELECT * FROM tasks"
    )
    tasks = db.cursor.fetchall()
    return tasks

#complete_task : تکمیل وظیفه 
#task_id : we should know which task is to be complete
#complete : all tasks will update
#where : just that task we say will be update
def complete_task(task_id):
    db.cursor.execute("""
        UPDATE tasks 
        SET status = 'completed'
        WHERE id = ?
    """, (task_id,))
    if db.cursor.rowcount > 0:
        db.connection.commit()
        return "Task completed successfully!"
    else:
        return "Task not found!"