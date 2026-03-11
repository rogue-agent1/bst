#!/usr/bin/env python3
"""Binary search tree."""
import sys
class Node:
    def __init__(self, v): self.v, self.l, self.r = v, None, None
class BST:
    def __init__(self): self.root = None
    def insert(self, v):
        if not self.root: self.root = Node(v); return
        n = self.root
        while True:
            if v < n.v:
                if not n.l: n.l = Node(v); return
                n = n.l
            else:
                if not n.r: n.r = Node(v); return
                n = n.r
    def inorder(self, n=None, first=True):
        if first: n = self.root
        if not n: return
        yield from self.inorder(n.l, False); yield n.v; yield from self.inorder(n.r, False)
t = BST()
for x in sys.argv[1:]: t.insert(int(x))
print(' '.join(map(str, t.inorder())))
