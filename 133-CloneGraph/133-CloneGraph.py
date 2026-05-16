# Last updated: 5/16/2026, 1:06:53 PM
1"""
2# Definition for a Node.
3class Node:
4    def __init__(self, val = 0, neighbors = None):
5        self.val = val
6        self.neighbors = neighbors if neighbors is not None else []
7"""
8
9from typing import Optional
10class Solution:
11    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
12        oldToNew = {}
13
14        def dfs(node):
15            if node in oldToNew:
16                return oldToNew[node]
17            
18            newNode = Node(node.val)
19
20            oldToNew[node] = newNode
21
22            for nei in node.neighbors:
23                newNode.neighbors.append(dfs(nei))
24            return newNode
25        
26        return dfs(node) if node else None