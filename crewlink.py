import sqlite3

connection = sqlite3.connect('ocean.db')

def create_link(e_id,n_id,capacity):
    cur = connection.cursor()
    cur.execute(
        f"SELECT * FROM crew WHERE aboard = {e_id} AND n_id = {n_id};"
    )

    cur.execute(
        f"INSERT INTO crew (aboard,n_id,capacity) VALUES (?, ?, ?);",
        (e_id,n_id,capacity)
    )

    connection.commit()