class ReadVerse:
    def __init__(self, number:int, text:str):
        self.number = number
        self.text = text

    def __str__(self):
        return f'verse {self.number}: {self.text}'

    def search(self, search_term: str, case_sensitive: bool = False) -> bool:
        text = self.text if case_sensitive else self.text.lower()
        term = search_term if case_sensitive else search_term.lower()
        return term in text
