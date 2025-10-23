import xml.etree.ElementTree as ET
from typing import Optional

from src.ReadVerse import ReadVerse
from src.ReadChapter import ReadChapter
from src.Book import Book

class Bible:
    def __init__(self, xml: str):
        self.xml = xml
        self.bible_name = ""
        self.books: list[Book] = []
        self._load_xml()

    def _load_xml(self):
        try:
            tree = ET.parse(self.xml)
            root = tree.getroot()


            bible_info = root.find('INFORMATION')
            if bible_info is not None:
                title = bible_info.find('TITLE')
                self.bible_name = title.text if title is not None else "Untitled"


            for book_element in root.findall('BIBLEBOOK'):
                book_number = int(book_element.get('bnumber', 0))
                book_name = book_element.get('bname', 'Unknown')
                book_short = book_element.get('bsname', 'Unknown')

                book = Book(book_number, book_name, book_short)


                for chapter_element in book_element.findall('CHAPTER'):
                    chapter_number = int(chapter_element.get('cnumber', 0))
                    chapter = ReadChapter(chapter_number)


                    for verse_element in chapter_element.findall('VERS'):
                        verse_number = int(verse_element.get('vnumber', 0))
                        verse_text = verse_element.text or ""
                        verse = ReadVerse(verse_number, verse_text)
                        chapter.add_verse(verse)

                    book.add_chapter(chapter)

                self.books.append(book)

            print(f"✓ Loaded {self.bible_name}")
            print(f"✓ Total books: {len(self.books)}")

        except FileNotFoundError:
            print(f"Error: File '{self.xml}' not found!")
        except ET.ParseError as e:
            print(f"Error parsing XML: {e}")

    def get_books(self,book_name)->Optional[Book]:
        book_name_lower =book_name.lower()
        for book in self.books:
            if (book.name.lower() == book_name_lower
                or book.short_name.lower() == book_name_lower):
                return book
        return None

    def list_all_available_books(self):
        for book in self.books:
            print(book)

    def read_verse(self, book_name: str, chapter_number: int, verse_number: int):
        book = self.get_books(book_name)
        if not book:
            print("Book not found.")
            return

        chapter = book.get_chapter(chapter_number)
        if not chapter:
            print("Chapter not found.")
            return

        verse = chapter.get_verse(verse_number)
        if not verse:
            print("Verse not found.")
            return

        print(f"\n{book.name} {chapter_number}:{verse_number}")
        print(f"{verse.text}")

    def search_for_word(self, word: str, book_name: Optional[str] = None,
               case_sensitive: bool = False, limit: int = 50):
        results_count = 0
        books_to_search = [self.get_book(book_name)] if book_name else self.books

        for book in books_to_search:
            if book is None:
                continue
            book_results = book.search(word, case_sensitive)
            if book_results:
                print(f"\n{book.name}:")
                print("-" * 40)
                for chapter_num, verses in book_results.items():
                    for verse in verses:
                        if results_count >= limit:
                            print(f"\n... (Showing first {limit} results)")
                            return

                        print(f"  {chapter_num}:{verse.number} - {verse.text}")
                        results_count += 1

        if results_count == 0:
            print("No results found.")
        else:
            print(f"\nTotal results: {results_count}")



