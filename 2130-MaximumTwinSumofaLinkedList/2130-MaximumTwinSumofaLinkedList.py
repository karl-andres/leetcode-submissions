# Last updated: 6/13/2026, 9:02:20 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def pairSum(self, head: Optional[ListNode]) -> int:
8        res = 0
9        len_pointer = head
10        # find length
11        n = 0
12        while len_pointer:
13            len_pointer = len_pointer.next
14            n += 1
15        
16
17        # reverse half of the list
18        prev, first = None, head
19        cnt = 0 
20        while first and cnt < n // 2:
21            temp = first.next
22            first.next = prev
23            prev = first
24            first = temp
25            cnt += 1
26        
27        second = prev
28
29        while first and second:
30            curr = first.val + second.val
31            res = max(res, curr)
32            first, second = first.next, second.next
33        
34        return res