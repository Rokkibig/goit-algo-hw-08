# GOIT HW-08 — Дерева (BST/AVL) та Купа (Heap)

## Файли
- `bst_avl_utils.py` — мінімальна реалізація BST і AVL з функціями:
  - `bst_insert(root, key)` — вставка в BST
  - `avl_insert(root, key)` — вставка в AVL (балансування)
  - `find_min(root)` — найменше значення в дереві
  - `sum_values(root)` — сума всіх значень у дереві
- `task1_min_value.py` — приклад знаходження мінімального значення (BST і AVL)
- `task2_sum_values.py` — приклад підрахунку суми (BST і AVL)
- `task3_cables_heap.py` — мінімальна сума з’єднання кабелів за допомогою купи

## Швидкий старт
```bash
# Завдання 1
python task1_min_value.py --tree bst  --values 7 3 9 1 5
python task1_min_value.py --tree avl  --values 7 3 9 1 5

# Завдання 2
python task2_sum_values.py --tree bst  --values 7 3 9 1 5
python task2_sum_values.py --tree avl  --values 7 3 9 1 5

# Завдання 3
python task3_cables_heap.py 8 4 6 12
```

## Примітка
- У всіх прикладах значення — цілі числа.
- AVL-вставка підтримує балансування (LL/LR/RR/RL).
