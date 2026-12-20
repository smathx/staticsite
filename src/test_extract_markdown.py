import unittest
from extract_markdown import extract_markdown_images, extract_markdown_links


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "![alt](url) ![alt2](url2)"
        expected = [("alt", "url"), ("alt2", "url2")]
        self.assertEqual(extract_markdown_images(text), expected)

    def test_extract_markdown_images2(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_no_match(self):
        matches = extract_markdown_images("This is text without any images")
        self.assertListEqual([], matches)

    def test_extract_markdown_images_multiple(self):
        text = "![alt](url) ![alt2](url2) ![alt3](url3)"
        expected = [("alt", "url"), ("alt2", "url2"), ("alt3", "url3")]
        self.assertEqual(extract_markdown_images(text), expected)

    def test_extract_markdown_links(self):
        text = "[alt](url) [alt2](url2)"
        expected = [("alt", "url"), ("alt2", "url2")]
        self.assertEqual(extract_markdown_links(text), expected)

    def test_extract_markdown_links_no_match(self):
        matches = extract_markdown_links("This is text without any links")
        self.assertListEqual([], matches)

    def test_extract_markdown_links_multiple(self):
        text = "[alt](url) [alt2](url2) [alt3](url3)"
        expected = [("alt", "url"), ("alt2", "url2"), ("alt3", "url3")]
        self.assertEqual(extract_markdown_links(text), expected)

    def test_extract_markdown_links_with_images(self):
        text = "![alt](url) [link](url2)"
        expected_links = [("link", "url2")]
        self.assertEqual(extract_markdown_links(text), expected_links)
        expected_images = [("alt", "url")]
        self.assertEqual(extract_markdown_images(text), expected_images)

    def test_extract_markdown_links2(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        expected = [
            ("to boot dev", "https://www.boot.dev"),
            ("to youtube", "https://www.youtube.com/@bootdotdev"),
        ]
        self.assertEqual(extract_markdown_links(text), expected)


if __name__ == "__main__":
    unittest.main()
