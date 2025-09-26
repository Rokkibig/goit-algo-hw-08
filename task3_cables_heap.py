# task3_cables_heap.py — мінімальні витрати з'єднання кабелів (heap)
import sys, heapq

def min_total_cost(lengths):
    if not lengths:
        return 0, []
    heap = list(lengths)
    heapq.heapify(heap)
    total = 0
    steps = []
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total += cost
        steps.append((a, b, cost))
        heapq.heappush(heap, cost)
    return total, steps

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Використання: python task3_cables_heap.py 8 4 6 12")
        sys.exit(1)
    lengths = list(map(int, sys.argv[1:]))
    total, steps = min_total_cost(lengths)
    print(f"Мінімальна сума витрат: {total}")
    for a,b,c in steps:
        print(f"З'єднати {a} + {b} = {c}")
