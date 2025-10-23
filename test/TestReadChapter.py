import unittest
from src.ReadChapter import ReadChapter
from src.ReadVerse import ReadVerse


class TestReadChapter(unittest.TestCase):

    def setUp(self):
        self.chapter = ReadChapter(1)
        self.verse1 = ReadVerse(1, "In the beginning God created the heaven and the earth.")
        self.verse2 = ReadVerse(2, "And the earth was without form, and void.")
        self.verse3 = ReadVerse(3, "And God said, Let there be light: and there was light.")

    def test_chapter_creation(self):
        self.assertEqual(self.chapter.chapter_number, 1)
        self.assertEqual(len(self.chapter.verses), 0)

    def test_add_verse(self):
        self.chapter.add_verse(self.verse1)
        self.assertEqual(len(self.chapter.verses), 1)

        self.chapter.add_verse(self.verse2)
        self.assertEqual(len(self.chapter.verses), 2)

    def test_get_verse_exists(self):
        self.chapter.add_verse(self.verse1)
        self.chapter.add_verse(self.verse2)

        verse = self.chapter.get_verse(1)
        self.assertIsNotNone(verse)
        self.assertEqual(verse.number, 1)
        self.assertEqual(verse.text, self.verse1.text)

    def test_get_verse_not_exists(self):
        self.chapter.add_verse(self.verse1)
        verse = self.chapter.get_verse(99)
        self.assertIsNone(verse)

    def test_search_in_chapter(self):
        self.chapter.add_verse(self.verse1)
        self.chapter.add_verse(self.verse2)
        self.chapter.add_verse(self.verse3)

        results = self.chapter.search("God")
        self.assertEqual(len(results), 2)

        results = self.chapter.search("light")
        self.assertEqual(len(results), 1)

        results = self.chapter.search("nonexistent")
        self.assertEqual(len(results), 0)

    def test_search_case_sensitive_in_chapter(self):
        self.chapter.add_verse(self.verse1)
        self.chapter.add_verse(self.verse2)

        results = self.chapter.search("God", case_sensitive=True)
        self.assertEqual(len(results), 1)

        results = self.chapter.search("god", case_sensitive=True)
        self.assertEqual(len(results), 0)



    def test_empty_chapter(self):
        self.assertEqual(len(self.chapter.verses), 0)
        verse = self.chapter.get_verse(1)
        self.assertIsNone(verse)
        results = self.chapter.search("anything")
        self.assertEqual(len(results), 0)