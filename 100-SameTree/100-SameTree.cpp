// Last updated: 11/11/2026, 5:29:49 PM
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
15        if (p == nullptr && q == nullptr) return true;
16        if (p == nullptr || q == nullptr) return false;
17        if (p->val != q->val) return false;
18
19        bool left = this->isSameTree(p->left, q->left);
20        bool right = this->isSameTree(p->right, q->right);
21
22        if (left == true && right == true) {
23            return true;
24        } else {
25            return false;
26        }
27    }
28};