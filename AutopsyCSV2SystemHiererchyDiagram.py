import csv
import os
import sys
from collections import defaultdict


# -----------------------------
# TREE DATA STRUCTURE
# -----------------------------

class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = {}

    def add_path(self, parts):
        if not parts:
            return
        head = parts[0]
        if head not in self.children:
            self.children[head] = TreeNode(head)
        self.children[head].add_path(parts[1:])


# -----------------------------
# CSV PROCESSING
# -----------------------------

def normalize_path(path):
    return path.strip("/")


def process_csv(csv_path, root):
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            location = row.get("Location", "").strip()
            name = row.get("Name", "").strip()

            if not location or name in ("[current folder]", "[parent folder]"):
                continue

            full_path = normalize_path(location)
            parts = full_path.split("/")
            root.add_path(parts)


# -----------------------------
# TREE PRINTING
# -----------------------------

def render_tree(node, prefix="", is_last=True, output_lines=None):
    if output_lines is None:
        output_lines = []

    connector = "└── " if is_last else "├── "
    output_lines.append(prefix + connector + node.name)

    children = list(node.children.values())
    for i, child in enumerate(children):
        last = i == len(children) - 1
        new_prefix = prefix + ("    " if is_last else "│   ")
        render_tree(child, new_prefix, last, output_lines)

    return output_lines


# -----------------------------
# MAIN
# -----------------------------

def main(input_folder, output_txt):
    root = TreeNode("Filesystem Root")

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".csv"):
            process_csv(os.path.join(input_folder, filename), root)

    tree_lines = [root.name]
    children = list(root.children.values())

    for i, child in enumerate(children):
        tree_lines.extend(
            render_tree(child, "", i == len(children) - 1)
        )

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(tree_lines))

    print("\n".join(tree_lines))
    print(f"\n✔ Filesystem tree written to: {output_txt}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python fs_tree.py <input_csv_folder> <output_tree.txt>")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])
