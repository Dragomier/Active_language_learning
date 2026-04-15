class Word:
    polish = ""
    english = ""
    def __init__(self, polish, english):
        self.polish = polish
        self.english = english

    @classmethod
    def polish(cls, polish):
        return cls(polish, "dupa")

    @classmethod
    def english(cls, english):
        return cls("dupa", english)

    def __str__(self):
        return f"{self.polish} -- {self.english}"




