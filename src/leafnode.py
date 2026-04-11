from htmlnode import HTMLNode

# leafnode.py
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, props=props)
        # ← remove the ValueError raise here

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")  # ← keep it only here
        if self.tag is None:
            return self.value
        props = self.props_to_html()
        return f"<{self.tag}{props}>{self.value}</{self.tag}>"