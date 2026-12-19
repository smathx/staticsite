import unittest

from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_initialization(self):
        node = HTMLNode(
            tag="div", value="Hello", children=None, props={"class": "container"}
        )
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Hello")
        self.assertIsNone(node.children)
        self.assertEqual(node.props, {"class": "container"})

    def test_initialization_with_defaults(self):
        node = HTMLNode()
        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_props_to_html(self):
        node = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(
            node.props_to_html(), ' href="https://www.google.com" target="_blank"'
        )

    def test_repr(self):
        node = HTMLNode(
            tag="div", value="Hello", children=None, props={"class": "container"}
        )
        self.assertEqual(
            repr(node), "HTMLNode(div, Hello, children: None, {'class': 'container'})"
        )


class TestLeafNode(unittest.TestCase):
    def test_initialization(self):
        node = LeafNode(tag="span", value="Hello", props={"class": "highlight"})
        self.assertEqual(node.tag, "span")
        self.assertEqual(node.value, "Hello")
        self.assertIsNone(node.children)
        self.assertEqual(node.props, {"class": "highlight"})

    def test_to_html(self):
        node = LeafNode(tag="span", value="Hello", props={"class": "highlight"})
        self.assertEqual(node.to_html(), '<span class="highlight">Hello</span>')

    def test_to_html_without_tag(self):
        node = LeafNode(tag=None, value="Hello")
        self.assertEqual(node.to_html(), "Hello")

    def test_to_html_without_value(self):
        node = LeafNode(tag="span", value=None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")
