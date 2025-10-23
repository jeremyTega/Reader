import unittest
from src.ReadVerse import ReadVerse
from src.ReadChapter import ReadChapter
from src.Book import Book
class TestBook(unittest.TestCase):


    def setUp(self):
        self.book = Book(1, "Genesis", "Gen")


        self.chapter1 = ReadChapter(1)
        self.chapter1.add_verse(ReadVerse(1, "In the beginning God created the heaven and the earth."))
        self.chapter1.add_verse(ReadVerse(2, "And the earth was without form, and void."))


        self.chapter2 = ReadChapter(2)
        self.chapter2.add_verse(ReadVerse(1, "Thus the heavens and the earth were finished."))
        self.chapter2.add_verse(ReadVerse(2, "And on the seventh day God ended his work."))

    def test_book_creation(self):
        self.assertEqual(self.book.number, 1)
        self.assertEqual(self.book.name, "Genesis")
        self.assertEqual(self.book.short_name, "Gen")
        self.assertEqual(len(self.book.chapters), 0)

    def test_add_chapter(self):
        self.book.add_chapter(self.chapter1)
        self.assertEqual(len(self.book.chapters), 1)

        self.book.add_chapter(self.chapter2)
        self.assertEqual(len(self.book.chapters), 2)

    def test_get_chapter_exists(self):
        self.book.add_chapter(self.chapter1)
        self.book.add_chapter(self.chapter2)

        chapter = self.book.get_chapter(1)
        self.assertIsNotNone(chapter)
        self.assertEqual(chapter.chapter_number, 1)

    def test_get_chapter_not_exists(self):
        self.book.add_chapter(self.chapter1)
        chapter = self.book.get_chapter(99)
        self.assertIsNone(chapter)

    def test_search_in_book(self):
        self.book.add_chapter(self.chapter1)
        self.book.add_chapter(self.chapter2)

        results = self.book.search("God")
        self.assertEqual(len(results), 2)
        self.assertIn(1, results)
        self.assertIn(2, results)

        results = self.book.search("beginning")
        self.assertEqual(len(results), 1)
        self.assertIn(1, results)

    def test_search_returns_correct_verses(self):
        self.book.add_chapter(self.chapter1)
        self.book.add_chapter(self.chapter2)

        results = self.book.search("God")

        self.assertEqual(len(results[1]), 1)
        self.assertEqual(results[1][0].number, 1)

        self.assertEqual(len(results[2]), 1)
        self.assertEqual(results[2][0].number, 2)

    def test_search_no_results(self):
        self.book.add_chapter(self.chapter1)
        results = self.book.search("nonexistent")
        self.assertEqual(len(results), 0)

    def test_book_str_representation(self):
        self.book.add_chapter(self.chapter1)
        self.book.add_chapter(self.chapter2)
        expected = "Genesis (Gen) - 2 chapters"
        self.assertEqual(str(self.book), expected)