// Last updated: 11/8/2026, 12:10:31 AM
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
14    int kthSmallest(TreeNode* root, int k) {
15        vector<int> in_order;
16        this->inorder(root, in_order);
17        return in_order[k - 1];
18    }
19
20    void inorder(TreeNode* node, vector<int>& in_order) {
21        if (node == nullptr) {
22            return;
23        }
24
25        inorder(node->left, in_order);
26        in_order.push_back(node->val);
27        inorder(node->right, in_order);
28    }
29};