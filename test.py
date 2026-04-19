from database_comm import give_random_words as random_words
from database_comm import change_score
from database_comm import calculate_score

def test_knowledge(how_many):
    polish, english = random_words(how_many)
    print(f"{polish} --> ")
    ans = str(input())
    if ans.lower() != english[0].lower():
        print(f"Niestety nie, poprawne tłumaczenie to: {polish} --> {english}")
        change_score(polish[0], False)
    else:
        print("Dobrze")
        change_score(polish[0], True)
    print(calculate_score(polish[0]))
test_knowledge(1)