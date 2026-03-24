import sqlite3
from db import queries
from config import path_db

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.grocery_list)
    print('bd is connected')
    conn.commit()
    conn.close()



def new_grocery(grocery, quantity):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert, (grocery, quantity))
    conn.commit()
    grocery_id = cursor.lastrowid
    conn.close()
    return grocery_id



def update_grocery(grocery_id, done):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute('UPDATE groceries SET done = ? WHERE id = ?',(done, grocery_id) )
    conn.commit()
    conn.close()


def get_grocery(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == 'all':
        cursor.execute(queries.select)
    elif filter_type == 'done':
        cursor.execute(queries.select_done)
    elif filter_type == 'not_done':
        cursor.execute(queries.select_notdone)

    groceries = cursor.fetchall()
    conn.close()
    return groceries    

def delete_grocery(grocery_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM groceries WHERE id = ?', (grocery_id, ))
    conn.commit()
    conn.close()



