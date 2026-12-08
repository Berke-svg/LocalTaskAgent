import sqlite3
#create database 
connection = sqlite3.connect("tasks.db")
#the interface through which we send database commands واسط
cursor = connection.cursor()
#create table 
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL ,
    due_date TEXT, 
    status TEXT DEFULT 'pending',
    create_at TEXT 
)
""")
connection.commit()

