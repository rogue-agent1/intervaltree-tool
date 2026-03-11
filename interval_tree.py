#!/usr/bin/env python3
"""interval_tree — Augmented BST for interval overlap queries. Zero deps."""

class Node:
    __slots__ = ('lo', 'hi', 'max_hi', 'left', 'right')
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        self.max_hi = hi
        self.left = self.right = None

class IntervalTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, lo, hi):
        self.root = self._insert(self.root, lo, hi)
        self.size += 1

    def _insert(self, node, lo, hi):
        if not node:
            return Node(lo, hi)
        if lo < node.lo:
            node.left = self._insert(node.left, lo, hi)
        else:
            node.right = self._insert(node.right, lo, hi)
        node.max_hi = max(node.max_hi, hi)
        return node

    def query(self, lo, hi):
        results = []
        self._query(self.root, lo, hi, results)
        return results

    def _query(self, node, lo, hi, results):
        if not node:
            return
        if node.lo <= hi and lo <= node.hi:
            results.append((node.lo, node.hi))
        if node.left and node.left.max_hi >= lo:
            self._query(node.left, lo, hi, results)
        if node.right and node.right.max_hi >= lo and node.lo <= hi:
            self._query(node.right, lo, hi, results)

    def all_intervals(self):
        result = []
        def inorder(node):
            if not node: return
            inorder(node.left)
            result.append((node.lo, node.hi))
            inorder(node.right)
        inorder(self.root)
        return result

def main():
    tree = IntervalTree()
    intervals = [(15,20),(10,30),(17,19),(5,20),(12,15),(30,40)]
    for lo, hi in intervals:
        tree.insert(lo, hi)
    print(f"Interval tree ({tree.size} intervals):")
    for lo, hi in tree.all_intervals():
        print(f"  [{lo}, {hi}]")
    for qlo, qhi in [(14,16),(21,23),(35,45)]:
        hits = tree.query(qlo, qhi)
        print(f"\nOverlap [{qlo},{qhi}]: {hits}")

if __name__ == "__main__":
    main()
