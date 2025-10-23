from typing import List, Optional, Dict

from src.ReadChapter import ReadChapter

class Book:
    def __init__(self, number: int, name: str, short_name: str):
        self.number = number
        self.name = name
        self.short_name = short_name
        self.chapters: List[ReadChapter] = []

    def add_chapter(self, chapter):
        self.chapters.append(chapter)

    def get_chapter(self, chapter_number: int)->Optional[ReadChapter]:
        for chapter in self.chapters:
            if chapter.chapter_number == chapter_number:
                return chapter
        return None

    def search(self, word: str, case_sensitive: bool = False) -> Dict[int, List[ReadChapter]]:
        results = {}
        for chapter in self.chapters:
            matches = chapter.search(word, case_sensitive)
            if matches:
                results[chapter.chapter_number] = matches
        return results

    def __str__(self):
        return f"{self.name} ({self.short_name}) - {len(self.chapters)} chapters"