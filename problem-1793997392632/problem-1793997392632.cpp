// Last updated: 11/6/2026, 3:36:32 PM
1/**
2 * Definition for singly-linked list.
3 * struct ListNode {
4 *     int val;
5 *     ListNode *next;
6 *     ListNode() : val(0), next(nullptr) {}
7 *     ListNode(int x) : val(x), next(nullptr) {}
8 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
9 * };
10 */
11class Solution {
12public:
13    ListNode* reverseList(ListNode* head) {
14        ListNode* dummy = head;
15        ListNode* prev = nullptr;
16        while (dummy != nullptr) {
17            ListNode* temp = dummy->next;
18            dummy->next = prev;
19            prev = dummy;
20            dummy = temp;
21        }
22        return prev;
23    }
24};