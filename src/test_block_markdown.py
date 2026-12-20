import unittest
from block_markdown import markdown_to_blocks, block_to_block_type, BlockType


class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        block = "# Heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_code(self):
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_quote(self):
        block = "> Quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_unordered_list(self):
        block = "- Item"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        block = "1. Item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_paragraph(self):
        block = "This is a paragraph."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_heading_prefix(self):
        block = "###Missing leading space."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_code_prefix(self):
        block = "```code without closing backticks"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_empty_block(self):
        block = ""
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_block_to_block_types(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
        block = "> quote\n> more quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        block = "- list\n- items"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
        block = "1. list\n2. items"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        markdown = "  This is a paragraph. \n\n This is another paragraph. "
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(blocks, ["This is a paragraph.", "This is another paragraph."])

    def test_markdown_to_blocks_with_trailing_newline(self):
        markdown = "This is a paragraph.\n\n\nThis is another paragraph.\n\n\n\n\n"
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(blocks, ["This is a paragraph.", "This is another paragraph."])

    def test_markdown_to_blocks_with_leading_newline(self):
        markdown = "\n\nThis is a paragraph.\n\nThis is another paragraph."
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(blocks, ["This is a paragraph.", "This is another paragraph."])

    def test_markdown_to_blocks_with_only_whitespace(self):
        markdown = "   \n\n   "
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_example(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


if __name__ == "__main__":
    unittest.main()
