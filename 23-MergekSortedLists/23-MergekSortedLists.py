# Last updated: 1/1/2027, 12:46:02 AM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6
7import heapq
8
9class Solution:
10    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
11        if not lists:
12            return None
13
14        heap = []
15
16        for i, node in enumerate(lists):
17            if not node:
18                continue
19            heapq.heappush(heap, (node.val, i, node))
20
21        head = slave = ListNode()
22        while heap:
23            val, idx, node = heapq.heappop(heap)
24
25            # upd new list and move forward
26            slave.next = ListNode(val)
27            slave = slave.next
28
29            # upd the node we just popped, and push back only if not null
30            node = node.next
31            if node:
32                heapq.heappush(heap, (node.val, idx, node))
33
34        return head.next