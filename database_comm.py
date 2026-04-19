import sqlite3 as sql
import random

def connect_with_db(query, params=()):
    conn = sql.connect("words.db")
    cursor = conn.cursor()
    cursor.execute(query, params)
    ans = cursor.fetchall()
    conn.commit()
    conn.close()
    return ans

def add_word(polish, english):
    connect_with_db(f"INSERT INTO WORDS (polish, english, attempts, positive) VALUES "
                    f"(?, ?, 0, 0)", (polish, english,))


def delete_word(polish = "", english = ""):
    connect_with_db(f"DELETE FROM WORDS WHERE polish = ? OR ENGLISH = ?", (polish, english,))

def show_words():
    ans = connect_with_db(f"SELECT * FROM WORDS")
    for row in ans:
        print(row)

def give_random_words(how_many):
    count = connect_with_db("SELECT COUNT(*) FROM WORDS")[0][0]
    arr = random.choices(range(1, count), k = how_many)
    placeholders = ",".join("?" for _ in arr)
    words = connect_with_db(f"SELECT * FROM WORDS WHERE id IN ({placeholders})", arr)
    return [
        [w[1] for w in words],
        [w[2] for w in words]
    ]

def calculate_score(polish_word):
    checked_word = connect_with_db(f"SELECT attempts, positive FROM WORDS WHERE polish = ?", (polish_word,))
    print(checked_word)
    attempts = checked_word[0][0]
    positive = checked_word[0][1]
    if attempts == 0:
        return 0
    else:
        return f"{round(int(positive)/int(attempts),2)*100}%"

def change_score(polish, good):
    if good:
        connect_with_db(f"UPDATE WORDS SET attempts = attempts + 1, positive = positive + 1 WHERE polish = ?;", (polish,))
    else:
        connect_with_db(f"UPDATE table_name SET attempt = attempt + 1 WHERE polish = '{polish}';")


