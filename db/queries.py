grocery_list = """
    CREATE TABLE IF NOT EXISTS groceries(
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        grocery TEXT NOT NULL,
        quantity INTEGER DEFAULT 1,
        done INTEGER DEFAULT 0
    )
"""


insert = 'INSERT INTO groceries (grocery, quantity) VALUES (?, ?)'

select = ' SELECT id, grocery, quantity, done FROM groceries'

select_done = "SELECT id, grocery, quantity, done FROM groceries WHERE done = 1"

select_notdone = "SELECT id, grocery, quantity, done FROM groceries WHERE done = 0"

update_list = 'UPDATE groceries SET grocery = ? WHERE id = ?'

delete = 'DELETE FROM groceries WHERE id = ?'
