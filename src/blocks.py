from enum import Enum
import re
from parentnode import ParentNode
from textnode import TextNode, TextType
from inline import text_to_textnodes, text_node_to_html_node
from leafnode import LeafNode

def markdown_to_blocks(markdown: str):
    # Split on double newlines
    raw_blocks = markdown.split("\n\n")
    
    # Strip whitespace and remove empty blocks
    blocks = [block.strip() for block in raw_blocks if block.strip()]
    
    return blocks

def text_to_children(text):
    """
    Convert a string of text with inline markdown to a list of HTMLNodes.
    """
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    # Heading: starts with 1-6 # followed by space
    if re.match(r"^#{1,6} ", lines[0]):
        return BlockType.HEADING

    # Code block: starts and ends with ```
    if lines[0].startswith("'''") and lines[-1].startswith("'''"):
        return BlockType.CODE

    # Quote block: every line starts with >
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # Unordered list: every line starts with - followed by space
    if all(re.match(r"^- ", line) for line in lines):
        return BlockType.UNORDERED_LIST

    # Ordered list: lines start with 1., 2., 3., ... incrementing
    if all(re.match(r"^\d+\. ", line) for line in lines):
        # check increment
        for idx, line in enumerate(lines):
            expected = f"{idx+1}. "
            if not line.startswith(expected):
                break
        else:
            return BlockType.ORDERED_LIST

    # default: paragraph
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> ParentNode:
    parent_children = []

    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            child_nodes = text_to_children(block)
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
            # wrap all lines in <p>
            quote_children = []
            for line in lines:
                quote_children.extend(text_to_children(line))
                # add <br> between lines except last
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
                # remove "1. ", "2. ", etc
                text = line.split(". ", 1)[1]
                li_nodes.append(ParentNode("li", text_to_children(text)))
            parent_children.append(ParentNode("ol", li_nodes))

    # wrap all in div
    return ParentNode("div", parent_children)