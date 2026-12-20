import unittest
from enum import Enum

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.TEXT)
        self.assertEqual(node, node2)

    def test_eq_false(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_false2(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node2", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is a text node", TextType.ITALIC, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.ITALIC, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_eq_unrelated_type(self):
        node = TextNode("This is a text node", TextType.TEXT)
        self.assertNotEqual(node, None)
        self.assertIs(node.__eq__("This is a text node"), NotImplemented)

    def test_eq_defers_to_other_operand(self):
        class Other:
            def __eq__(self, other):
                return isinstance(other, TextNode)

        node = TextNode("This is a text node", TextType.TEXT)
        self.assertEqual(node, Other())

    def test_repr(self):
        node = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
        self.assertEqual(
            "TextNode(This is a text node, text, https://www.boot.dev)", repr(node)
        )

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_code(self):
        node = TextNode("Code text", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "Code text")

    def test_link(self):
        node = TextNode("Link text", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Link text")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})

    def test_image(self):
        node = TextNode("Alt text", TextType.IMAGE, "https://www.boot.dev/image.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://www.boot.dev/image.png", "alt": "Alt text"},
        )

    def test_link_and_image_require_url(self):
        for text_type in (TextType.LINK, TextType.IMAGE):
            with self.subTest(text_type=text_type):
                with self.assertRaisesRegex(ValueError, "must have a URL"):
                    text_node_to_html_node(TextNode("text", text_type))

    def test_link_and_image_allow_empty_url(self):
        for text_type, props in (
            (TextType.LINK, {"href": ""}),
            (TextType.IMAGE, {"src": "", "alt": "text"}),
        ):
            with self.subTest(text_type=text_type):
                node = text_node_to_html_node(TextNode("text", text_type, ""))
                self.assertEqual(node.props, props)

    def test_unknown_text_type(self):
        class UnknownTextType(Enum):
            UNKNOWN = "unknown"

        node = TextNode("Unknown text", UnknownTextType.UNKNOWN)
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)


if __name__ == "__main__":
    unittest.main()
