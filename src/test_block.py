# test_block.py

import unittest
from blocks import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Subheading"), BlockType.HEADING)

    def test_code(self):
        self.assertEqual(
            block_to_block_type("'''\ncode line\n'''"), BlockType.CODE
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type("> quote line 1\n> quote line 2"), BlockType.QUOTE
        )

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- item 1\n- item 2"), BlockType.UNORDERED_LIST
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. first\n2. second\n3. third"), BlockType.ORDERED_LIST
        )

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("This is a normal paragraph."), BlockType.PARAGRAPH
        )

if __name__ == "__main__":
    unittest.main()