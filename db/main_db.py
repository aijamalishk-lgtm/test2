import sqlite3
from config import DB_NAME
from db import queries

conn = sqlite3.connect(DB_NAME, check_same_thread=False)
cursor = conn.cursor()

def init_db():
    cursor.execute(queries.CREATE_TABLE)
    conn.commit()

def add_item(name):
    cursor.execute(queries.INSERT_ITEM, (name,))
    conn.commit()

def get_items(filter_type="all"):
    if filter_type == "completed":
        cursor.execute(queries.GET_COMPLETED)
    elif filter_type == "active":
        cursor.execute(queries.GET_ACTIVE)
    else:
        cursor.execute(queries.GET_ALL)
    return cursor.fetchall()

def update_item(item_id, completed):
    cursor.execute(queries.UPDATE_STATUS, (completed, item_id))
    conn.commit()

def delete_item(item_id):
    cursor.execute(queries.DELETE_ITEM, (item_id,))
    conn.commit()