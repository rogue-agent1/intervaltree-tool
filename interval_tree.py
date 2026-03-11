#!/usr/bin/env python3
"""Interval tree with overlap queries. Input: 'lo hi' per line."""
import sys
class Node:
    def __init__(self,lo,hi): self.lo,self.hi,self.mx,self.l,self.r=lo,hi,hi,None,None
def insert(root,lo,hi):
    if not root: return Node(lo,hi)
    if lo<root.lo: root.l=insert(root.l,lo,hi)
    else: root.r=insert(root.r,lo,hi)
    root.mx=max(root.mx,hi)
    return root
def overlap(root,lo,hi):
    if not root: return []
    res=[]
    if root.lo<=hi and lo<=root.hi: res.append((root.lo,root.hi))
    if root.l and root.l.mx>=lo: res+=overlap(root.l,lo,hi)
    if root.r and root.lo<=hi: res+=overlap(root.r,lo,hi)
    return res
root=None
intervals=[]
for line in sys.stdin:
    p=line.split()
    if len(p)>=2: lo,hi=int(p[0]),int(p[1]); root=insert(root,lo,hi); intervals.append((lo,hi))
q_lo=int(sys.argv[1]) if len(sys.argv)>1 else intervals[0][0]
q_hi=int(sys.argv[2]) if len(sys.argv)>2 else intervals[0][1]
res=overlap(root,q_lo,q_hi)
print(f"Query [{q_lo},{q_hi}] overlaps {len(res)} interval(s):")
for lo,hi in res: print(f"  [{lo},{hi}]")
