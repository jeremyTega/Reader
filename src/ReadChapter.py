from typing import Optional, List

from src.ReadVerse import ReadVerse


class ReadChapter:
    def __init__(self, chapter_number:int):
        self.chapter_number = chapter_number
        self.verses:list[ReadVerse] = []

    def add_verse(self, verse):
        self.verses.append(verse)

    def get_verse(self, verse_number: int) -> Optional[ReadVerse]:
       for verse in self.verses:
            if verse.number == verse_number:
                return  verse
       return None

    def search(self, search_term: str, case_sensitive: bool = False) -> List[ReadVerse]:
        return [v for v in self.verses if v.search(search_term, case_sensitive)]

    def __str__(self):
        return f"Chapter {self.chapter_number} ({len(self.verses)} verses)"