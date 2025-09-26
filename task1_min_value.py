# task1_min_value.py — знаходження найменшого значення (BST/AVL)
import argparse
from bst_avl_utils import build_tree, find_min

def main():
    p = argparse.ArgumentParser(description="Min value in BST/AVL")
    p.add_argument("--tree", choices=["bst","avl"], default="bst")
    p.add_argument("--values", nargs="+", type=int, required=True)
    args = p.parse_args()

    root = build_tree(args.tree, args.values)
    m = find_min(root)
    print(f"Мінімальне значення ({args.tree.upper()}): {m}")

if __name__ == "__main__":
    main()
