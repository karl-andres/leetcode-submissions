// Last updated: 11/8/2026, 12:15:03 AM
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
15        int cnt = 0;
16        int ans;
17        this->inorder(root, cnt, ans, k);
18        return ans;
19    }
20
21    void inorder(TreeNode* node, int &cnt, int &ans, int &k) {
22        if (node == nullptr) {
23            return;
24        }
25
26        this->inorder(node->left, cnt, ans, k);
27        cnt++;
28        if (cnt == k) {
29            ans = node->val;
30            return;
31        }
32        this->inorder(node->right, cnt, ans, k);
33    }
34};