import re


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
