# Last updated: 6/6/2026, 9:17:49 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7
8class Solution:
9    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
10        children = set()
11        nodes = defaultdict(list)
12        for parent_val, child, isLeft in descriptions:
13            if parent_val not in nodes:
14                node = TreeNode(parent_val)
15                nodes[parent_val] = node
16            else:
17                node = nodes[parent_val]
18            
19            if isLeft:
20                if child not in nodes:
21                    c_node = TreeNode(child)
22                    nodes[child] = c_node
23                    node.left = c_node
24                    children.add(child)
25                else:
26                    c_node = nodes[child]
27                    node.left = c_node
28                    children.add(child)
29            else:
30                if child not in nodes:
31                    c_node = TreeNode(child)
32                    nodes[child] = c_node
33                    node.right = c_node
34                    children.add(child)
35                else:
36                    c_node = nodes[child]
37                    node.right = c_node
38                    children.add(child)
39        for parent_val, child, isLeft in descriptions:
40            if parent_val not in children:
41                return nodes[parent_val]