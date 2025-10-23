import unittest
from src.ReadVerse import ReadVerse

class TestReadVerse(unittest.TestCase):
    def setUp(self):
        self.verse = ReadVerse(1, "In the beginning God created the heaven and the earth.")


    def test_verse_creation(self):
        self.assertEqual(self.verse.number, 1)
        self.assertEqual(self.verse.text, "In the beginning God created the heaven and the earth.")

    def test_search_case_insensitive(self):
        self.assertTrue(self.verse.search("god"))
        self.assertTrue(self.verse.search("GOD"))
        self.assertTrue(self.verse.search("beginning"))
        self.assertFalse(self.verse.search("jesus"))

    def test_search_case_sensitive(self):
        self.assertTrue(self.verse.search("God", case_sensitive=True))
        self.assertFalse(self.verse.search("god", case_sensitive=True))
        self.assertTrue(self.verse.search("beginning", case_sensitive=True))

    def test_search_with_phrase(self):
        self.assertTrue(self.verse.search("God created"))
        self.assertTrue(self.verse.search("the heaven"))
        self.assertFalse(self.verse.search("heaven the"))

    def test_search_empty_string(self):
         self.assertTrue(self.verse.search(""))

    def test_verse_with_empty_text(self):
        empty_verse = ReadVerse(2, "")
        self.assertEqual(empty_verse.text, "")
        self.assertFalse(empty_verse.search("word"))