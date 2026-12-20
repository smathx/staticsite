import re
from textnode import TextNode, TextType


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        elements = extract_markdown_images(node.text)
        if len(elements) == 0:
            new_nodes.append(node)
            continue

        text_start = 0
        for alt_text, url in elements:
            # build the image we're looking for ???? flakey
            image_text = f"![{alt_text}]({url})"
            image_start = node.text.find(image_text, text_start)

            # found text in front of image
            if image_start > text_start:
                new_nodes.append(
                    TextNode(node.text[text_start:image_start], TextType.TEXT)
                )

            new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
            text_start = image_start + len(image_text)

        # append any remaining text after the last image
        if text_start < len(node.text):
            new_nodes.append(TextNode(node.text[text_start:], TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        elements = extract_markdown_links(node.text)
        text_start = 0
        for alt_text, url in elements:
            # build the link we're looking for ???? flakey
            link_text = f"[{alt_text}]({url})"
            link_start = node.text.find(link_text, text_start)

            # found text in front of link
            if link_start > text_start:
                new_nodes.append(
                    TextNode(node.text[text_start:link_start], TextType.TEXT)
                )

            new_nodes.append(TextNode(alt_text, TextType.LINK, url))
            text_start = link_start + len(link_text)

        # append any remaining text after the last link
        if text_start < len(node.text):
            new_nodes.append(TextNode(node.text[text_start:], TextType.TEXT))

    return new_nodes


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text_parts = node.text.split(delimiter)

        if len(text_parts) % 2 == 0:
            raise ValueError(f"Unmatched delimiter in text <{node.text}>")

        for i in range(len(text_parts)):
            part = text_parts[i]

            # Skip empty parts
            if part == "":
                continue

            # inline parts are always odd
            if i % 2 == 1:
                new_nodes.append(TextNode(part, text_type))
            else:
                new_nodes.append(TextNode(part, TextType.TEXT))

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    # matching ![alt_text](url)
    pattern = r"!\[(.*?)\]\((.*?)\)"
    matches = re.findall(pattern, text)
    return [(match[0], match[1]) for match in matches]


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    # matching [alt_text](url)
    pattern = r"(?<!\!)\[(.*?)\]\((.*?)\)"
    matches = re.findall(pattern, text)
    return [(match[0], match[1]) for match in matches]
