import os
import sys
from copy_static import copy_static
from generate_page import generate_pages_recursive

def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    copy_static(
        os.path.join(root, "static"),
        os.path.join(root, "docs")
    )

    generate_pages_recursive(
        os.path.join(root, "content"),
        os.path.join(root, "template.html"),
        os.path.join(root, "docs"),
        basepath
    )

if __name__ == "__main__":
    main()