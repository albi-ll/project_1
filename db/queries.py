 # C-R-U-D
# C- CREATE , R--READ, U-UPDATE, DELETE

task_table = """CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
        )
        """

#create - создании записи
insert_task = 'INSERT INTO tasks (task) VALUES (?)'

#read - просмотр записи
select_task = 'SELECT id, FROM tasks' 

#update - Обновить запись
update_task = 'UPDATE tasks SET task = ? WHERE id = ?'

# Delete - Удаление записи
delete_task = 'DELETE FROM tasks WHERE id = ?'  

