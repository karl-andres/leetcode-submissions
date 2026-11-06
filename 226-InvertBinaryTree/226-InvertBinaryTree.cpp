// Last updated: 11/6/2026, 12:38:06 PM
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
14    TreeNode* invertTree(TreeNode* root) {
15        if (root == nullptr) {
16            return nullptr;
17        }
18
19        TreeNode* temp = root->left;
20        root->left = root->right;
21        root->right = temp;
22        invertTree(root->left);
23        invertTree(root->right);
24
25        return root;
26    }
27};