import sqlite3

def createdb():
    conn = sqlite3.connect('test_2.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS test_2 (
        id_db INTEGER PRIMARY KEY AUTOINCREMENT,
        champion_db TEXT NOT NULL,
        win_db BOOLEAN NOT NULL,
        game_name_db STRINGS NOT NULL,
        tag_line_db STRINGS NOT NULL
    );
    ''')

    conn.commit()
    conn.close()


def postdb(champion,win,gamename,tagline):
    conn = sqlite3.connect('test_2.db')
    cursor = conn.cursor()

    cursor.execute('INSERT INTO test_2(champion_db,win_db,game_name_db,tag_line_db) VALUES(?,?,?,?)', (champion,win,gamename,tagline))

    conn.commit()
    conn.close()

def getdb():
    conn = sqlite3.connect("test_2.db")
    cursor = conn.cursor()
    
    cursor.execute('SELECT champion_db,win_db,game_name_db,tag_line_db FROM test_2 ORDER BY id_db DESC LIMIT 1')
    rows_max_element = cursor.fetchall()

    conn.close()
    
    return rows_max_element
