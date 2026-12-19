from textnode import TextNode, TextType

def main() -> None:
    node = TextNode("Some text", TextType.BOLD, "https://google.com")
    print(node)

if __name__ == "__main__":
    main()
