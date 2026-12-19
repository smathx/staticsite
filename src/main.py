from textnode import TextNode, TextType

def main() -> None:
    node = TextNode("Some text", TextType.BOLD_TEXT, "https://google.com")
    print(node)

main()
