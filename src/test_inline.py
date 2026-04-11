import unittest
from inline import *
from textnode import TextNode, TextType


class TestInline(unittest.TestCase):

    def test_extract_markdown_images(self):
        text = "![alt](url)"
        result = extract_markdown_images(text)
        self.assertEqual(result, [("alt", "url")])

    def test_extract_markdown_links(self):
        text = "[link](url)"
        result = extract_markdown_links(text)
        self.assertEqual(result, [("link", "url")])

    def test_image_not_link(self):
        text = "![img](url)"
        
        images = extract_markdown_images(text)
        links = extract_markdown_links(text)

        self.assertEqual(images, [("img", "url")])
        self.assertEqual(links, [])

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` "
            "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )


if __name__ == "__main__":
    unittest.main()