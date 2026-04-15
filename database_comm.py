import sqlite3 as sql

def connect_with_db(query):
    conn = sql.connect("words.db")
    cursor = conn.cursor()
    cursor.execute(query)
    ans = cursor.fetchall()
    conn.commit()
    conn.close()
    return ans

def add_word(polish, english):
    connect_with_db(f"INSERT INTO WORDS (polish, english) VALUES ('{polish}', '{english}')")

def show_words():
    ans = connect_with_db(f"SELECT * FROM WORDS")
    for row in ans:
        print(row)

