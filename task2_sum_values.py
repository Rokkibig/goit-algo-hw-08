# task2_sum_values.py — сума всіх значень (BST/AVL)
import argparse
from bst_avl_utils import build_tree, sum_values

def main():
    p = argparse.ArgumentParser(description="Sum of values in BST/AVL")
    p.add_argument("--tree", choices=["bst","avl"], default="bst")
    p.add_argument("--values", nargs="+", type=int, required=True)
    args = p.parse_args()

    root = build_tree(args.tree, args.values)
    s = sum_values(root)
    print(f"Сума значень ({args.tree.upper()}): {s}")

if __name__ == "__main__":
    main()
