CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
"""

INSERT_TASK = "INSERT INTO tasks (text) VALUES (?)"

GET_TASKS = "SELECT id, text, completed FROM tasks"

UPDATE_TASK = "UPDATE tasks SET text = ? WHERE id = ?"

TOGGLE_TASK = "UPDATE tasks SET completed = ? WHERE id = ?"

DELETE_TASK = "DELETE FROM tasks WHERE id = ?"