# Last updated: 10/16/2026, 7:17:02 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
8        # output linked list
9        head = ListNode(0, None)
10        curr = head
11        carry = 0
12        while l1 or l2 or carry:
13            l1_val = l1.val if l1 else 0
14            l2_val = l2.val if l2 else 0
15
16            curr_sum = l1_val + l2_val + carry
17
18            # get the num u put inside the output linked list
19            actual_output = curr_sum % 10
20            curr.next = ListNode(actual_output)
21
22            # calculate the new carry for ongoing numbers
23            carry = curr_sum // 10
24
25            # increment to new shits and giggles
26            l1 = l1.next if l1 else None
27            l2 = l2.next if l2 else None
28            curr = curr.next
29
30        return head.next