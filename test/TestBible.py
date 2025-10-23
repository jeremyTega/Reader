import unittest
from src.Bible import Bible

class TestBible(unittest.TestCase):

    def test_bible_loads_xml(self):
        try:
            bible = Bible(r"C:\Users\TEGA JEREMY\Desktop\SF_2009-01-23_ENG_KJV_(KING JAMES VERSION)(2).xml")
            self.assertIsNotNone(bible.bible_name)
            self.assertGreater(len(bible.books), 0)
        except FileNotFoundError:
            self.skipTest("XML file not found ")

