"""
Block-level markdown is just the separation of different sections of an entire
document. In well-written markdown (which we'll just assume is the only thing
going into our generator) blocks are separated by a single blank line.
"""

import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip()]


def block_to_block_type(block: str) -> BlockType:
    # blocks can be multi-line
    lines = block.split("\n")

    if re.search(r"^#{1,6} ", block):
        return BlockType.HEADING

    # code block is multi-line with ``` at start and end
    if len(lines) > 1 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE

    # all lines in a quote block start with >
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # all lines in an unordered list start with -
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # ordered list starts with 1. and increments by 1 for each subsequent line
    if block.startswith("1. "):
        expected_number = 1
        for line in lines:
            if not line.startswith(f"{expected_number}. "):
                return BlockType.PARAGRAPH
            expected_number += 1
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
