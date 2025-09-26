# bst_avl_utils.py — мінімальна BST/AVL та утиліти

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable

@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    height: int = 1  # для AVL

# -------- BST --------
def bst_insert(root: Optional[Node], key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    else:
        root.right = bst_insert(root.right, key)
    return root

# -------- AVL helpers --------
def height(n: Optional[Node]) -> int:
    return n.height if n else 0

def fix_height(n: Node) -> None:
    n.height = max(height(n.left), height(n.right)) + 1

def balance_factor(n: Node) -> int:
    return height(n.left) - height(n.right)

def rotate_right(p: Node) -> Node:
    q = p.left
    assert q is not None
    p.left = q.right
    q.right = p
    fix_height(p)
    fix_height(q)
    return q

def rotate_left(q: Node) -> Node:
    p = q.right
    assert p is not None
    q.right = p.left
    p.left = q
    fix_height(q)
    fix_height(p)
    return p

def balance(n: Node) -> Node:
    fix_height(n)
    bf = balance_factor(n)
    if bf == 2:
        if balance_factor(n.left) < 0:
            n.left = rotate_left(n.left)  # type: ignore
        return rotate_right(n)
    if bf == -2:
        if balance_factor(n.right) > 0:
            n.right = rotate_right(n.right)  # type: ignore
        return rotate_left(n)
    return n

def avl_insert(root: Optional[Node], key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = avl_insert(root.left, key)
    else:
        root.right = avl_insert(root.right, key)
    return balance(root)

# -------- Загальні функції --------
def find_min(root: Optional[Node]) -> int:
    if root is None:
        raise ValueError("Дерево порожнє")
    cur = root
    while cur.left:
        cur = cur.left
    return cur.key

def sum_values(root: Optional[Node]) -> int:
    if root is None:
        return 0
    return root.key + sum_values(root.left) + sum_values(root.right)

def build_tree(kind: str, values: Iterable[int]) -> Optional[Node]:
    root: Optional[Node] = None
    if kind.lower() == "bst":
        for v in values:
            root = bst_insert(root, v)
    elif kind.lower() == "avl":
        for v in values:
            root = avl_insert(root, v)
    else:
        raise ValueError("kind повинен бути 'bst' або 'avl'")
    return root
