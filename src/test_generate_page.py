import unittest
from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = "#   My Title  \nSome content"
        self.assertEqual(extract_title(markdown), "My Title")

    def test_no_title(self):
        markdown = "No title here"
        with self.assertRaises(ValueError):
            extract_title(markdown)


if __name__ == "__main__":
    unittest.main()
