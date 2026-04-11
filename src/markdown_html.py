# markdown_html.py

from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode
from textnode import TextNode, TextType
from inline import text_to_textnodes, text_node_to_html_node, text_to_children
from blocks import markdown_to_blocks, block_to_block_type, BlockType


def markdown_to_html_node(markdown: str) -> ParentNode:
    """
    Converts a full markdown document into a single parent HTMLNode (<div>)
    containing all child blocks as nested HTMLNodes.
    """
    parent_children = []

    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            text = " ".join(block.split("\n"))  # ← join newlines with spaces
            child_nodes = text_to_children(text)
            parent_children.append(ParentNode("p", child_nodes))

        elif block_type == BlockType.HEADING:
            # Determine heading level by counting leading #
            level = len(block.split(" ")[0])
            text = block[level + 1 :]  # skip "# " prefix
            child_nodes = text_to_children(text)
            parent_children.append(ParentNode(f"h{level}", child_nodes))

        elif block_type == BlockType.CODE:
            # Remove ``` markers
            code_text = "\n".join(block.split("\n")[1:-1])
            text_node = TextNode(code_text, TextType.TEXT)
            leaf = text_node_to_html_node(text_node)
            # Wrap in <pre><code>
            parent_children.append(
                ParentNode("pre", [ParentNode("code", [leaf])])
            )

        elif block_type == BlockType.QUOTE:
            lines = [line.lstrip("> ").rstrip() for line in block.split("\n")]
            quote_children = []
            for line in lines:
                quote_children.extend(text_to_children(line))
                if line != lines[-1]:
                    quote_children.append(LeafNode("br", ""))
            parent_children.append(ParentNode("blockquote", quote_children))

        elif block_type == BlockType.UNORDERED_LIST:
            li_nodes = []
            for line in block.split("\n"):
                text = line[2:]  # remove "- "
                li_nodes.append(ParentNode("li", text_to_children(text)))
            parent_children.append(ParentNode("ul", li_nodes))

        elif block_type == BlockType.ORDERED_LIST:
            li_nodes = []
            for line in block.split("\n"):
                text = line.split(". ", 1)[1]  # remove "1. ", "2. ", etc
                li_nodes.append(ParentNode("li", text_to_children(text)))
            parent_children.append(ParentNode("ol", li_nodes))

    # Wrap everything in a single <div>
    return ParentNode("div", parent_children)