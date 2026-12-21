"""
Convert Markdown content to HTML.
"""

import re
from unittest import case

from htmlnode import HTMLNode, ParentNode
from block_markdown import BlockType, block_to_block_type, markdown_to_blocks
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType


def markdown_to_html_node(markdown: str) -> HTMLNode:
    children: list[HTMLNode] = []
    root = ParentNode("div", children)

    blocks: list[str] = markdown_to_blocks(markdown)
    for block in blocks:
        text_nodes: list[TextNode] = []
        child_nodes: list[HTMLNode] = []
        html_tag: str | None = None

        block_type = block_to_block_type(block)

        match block_type:
            case BlockType.PARAGRAPH:
                # replace newlines with spaces for paragraphs
                text = block.replace("\n", " ")
                text_nodes = text_to_textnodes(text)
                html_tag = "p"

            case BlockType.CODE:
                # strip leading and trailing backticks and newlines for code blocks
                text = block.strip("`\n") + "\n"
                text_nodes = [TextNode(text, TextType.CODE)]
                html_tag = "pre"

            case BlockType.HEADING:
                # number of hashes determines the heading level
                level = 1
                while block.startswith("#" * (level + 1)):
                    level += 1

                # strip leading hashes and following spaces
                text = block.lstrip("#").strip()
                text_nodes = text_to_textnodes(text)
                html_tag = f"h{level}"

            case BlockType.QUOTE:
                # strip leading "> " from each line in the block
                text = " ".join(line.lstrip("> ").strip() for line in block.split("\n"))
                text_nodes = text_to_textnodes(text)
                html_tag = "blockquote"

            case BlockType.UNORDERED_LIST:
                items = block.split("\n")
                for item in items:
                    if item.startswith("- "):
                        text = item[2:].strip()
                        text_nodes = text_to_textnodes(text)
                        list_child_nodes = [
                            text_node_to_html_node(tn) for tn in text_nodes
                        ]
                        list_html_nodes = ParentNode("li", list_child_nodes)
                        child_nodes.append(list_html_nodes)
                html_tag = "ul"

            case BlockType.ORDERED_LIST:
                items = block.split("\n")
                for item in items:
                    # if the item starts with a number followed by ". ", strip the number and ". " and create a list item
                    if re.match(r"^\d+\. ", item):
                        _, list_text = item.split(". ", 1)
                        text = list_text.strip()
                        text_nodes = text_to_textnodes(text)
                        list_child_nodes = [
                            text_node_to_html_node(tn) for tn in text_nodes
                        ]
                        list_html_nodes = ParentNode("li", list_child_nodes)
                        child_nodes.append(list_html_nodes)
                html_tag = "ol"

            case _:
                raise ValueError(f"Unhandled block type: {block_type}")

        if child_nodes == []:
            child_nodes = [text_node_to_html_node(tn) for tn in text_nodes]
        html_nodes = ParentNode(html_tag, child_nodes)
        children.append(html_nodes)

    return root
