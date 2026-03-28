#!/usr/bin/env python3
"""interval_tree - Interval tree for overlap and intersection queries."""
import sys, json

class Node:
    def __init__(self, lo, hi, data=None):
        self.lo, self.hi, self.data = lo, hi, data
        self.max_hi = hi
        self.left = self.right = None

class IntervalTree:
    def __init__(self): self.root = None
    def insert(self, lo, hi, data=None):
        self.root = self._insert(self.root, lo, hi, data)
    def _insert(self, node, lo, hi, data):
        if not node: return Node(lo, hi, data)
        if lo < node.lo: node.left = self._insert(node.left, lo, hi, data)
        else: node.right = self._insert(node.right, lo, hi, data)
        node.max_hi = max(node.max_hi, hi)
        return node
    def query(self, lo, hi):
        results = []
        self._query(self.root, lo, hi, results)
        return results
    def _query(self, node, lo, hi, results):
        if not node: return
        if node.lo <= hi and lo <= node.hi:
            results.append((node.lo, node.hi, node.data))
        if node.left and node.left.max_hi >= lo:
            self._query(node.left, lo, hi, results)
        self._query(node.right, lo, hi, results)
    def all(self):
        result = []
        self._inorder(self.root, result)
        return result
    def _inorder(self, node, result):
        if not node: return
        self._inorder(node.left, result)
        result.append((node.lo, node.hi, node.data))
        self._inorder(node.right, result)

def demo():
    tree = IntervalTree()
    intervals = [(1,5,'A'),(3,8,'B'),(6,10,'C'),(12,15,'D'),(2,4,'E')]
    for lo,hi,d in intervals: tree.insert(lo, hi, d)
    print("All intervals:")
    for lo,hi,d in tree.all(): print(f"  [{lo},{hi}] {d}")
    print(f"\nOverlapping [4,7]:")
    for lo,hi,d in tree.query(4, 7): print(f"  [{lo},{hi}] {d}")

def main():
    args = sys.argv[1:]
    if not args or args[0] == 'demo': demo()

if __name__ == '__main__': main()
