from textnode import TextNode, TextType

def main():

    node = TextNode("Hello World", TextType.BOLD, url="https://example.com" )

    print(node)

if __name__ == "__main__":
    main()