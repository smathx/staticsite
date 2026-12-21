import os
from markdown_html import markdown_to_html_node


def extract_title(markdown: str) -> str:
    """Extract title from markdown content"""
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()

    raise ValueError("No title found in markdown content")


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(
        f"Generating page from {from_path} using template {template_path} to {dest_path}"
    )

    # read markdown file
    with open(from_path, "r") as f:
        markdown = f.read()

    # read template file
    with open(template_path, "r") as f:
        template = f.read()

    # convert markdown to HTML
    content = markdown_to_html_node(markdown).to_html()

    # extract title from markdown file NOT content
    title = extract_title(markdown)

    # replace placeholders to generate page
    page = template.replace("{{ Title }}", title).replace("{{ Content }}", content)

    # create destination path and write generated page to destination file
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(page)
