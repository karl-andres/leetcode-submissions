// Last updated: 11/6/2026, 2:59:58 PM
1/**
2 * Definition for a binary tree node.
3 * struct TreeNode {
4 *     int val;
5 *     TreeNode *left;
6 *     TreeNode *right;
7 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
8 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
9 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
10 * };
11 */
12class Solution {
13public:
14    bool isSameTree(TreeNode* p, TreeNode* q) {
15        // check structure
16        if (p == nullptr && q == nullptr) {
17            return true;
18        } else if ((p == nullptr && q != nullptr) || (p != nullptr && q == nullptr)) {
19            return false;
20        }
21
22        // check vals
23        if (p->val != q->val) {
24            return false;
25        }
26
27        // check if subtrees match if so, then whole thing really is just
28        // check root val, do left and right subtree match?
29        return isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
30    }
31};