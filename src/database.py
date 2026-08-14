import sqlite3

def createdb():
    conn = sqlite3.connect('test_1.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS test_1 (
        id_db INTEGER PRIMARY KEY AUTOINCREMENT,
        champion_db TEXT NOT NULL,
        win_db BOOLEN NOT NULL
    );
    ''')

    conn.commit()
    conn.close()


def postdb(champion,win):
    conn = sqlite3.connect('test_1.db')
    cursor = conn.cursor()

    cursor.execute('INSERT INTO test_1(champion_db,win_db) VALUES(?,?)', (champion,win))

    conn.commit()
    conn.close()

def getdb():
    conn = sqlite3.connect("test_1.db")
    cursor = conn.cursor()
    
    cursor.execute('SELECT champion_db,win_db FROM test_1 ORDER BY id_db DESC LIMIT 1')
    rows_max_element = cursor.fetchall()

    conn.close()
    
    return rows_max_element
