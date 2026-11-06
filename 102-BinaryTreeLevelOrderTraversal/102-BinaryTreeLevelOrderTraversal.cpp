// Last updated: 11/6/2026, 3:20:35 PM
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
14    vector<vector<int>> levelOrder(TreeNode* root) {
15        if (root == nullptr) { return {}; }
16
17        queue<TreeNode*> que;
18        que.push(root);
19
20        vector<vector<int>> res;
21
22        while (!que.empty()) {
23            vector<int> currLevel;
24
25            int size = que.size(); // must do instead of putting it inside for loop
26
27            currLevel.reserve(size); // slight optimization to let compiler know, so no unnecessary reallocates
28
29            for (int i = 0; i < size; i++) {
30                TreeNode* node = que.front();
31                que.pop();
32
33                currLevel.push_back(node->val);
34
35                if (node->left != nullptr) {
36                    que.push(node->left);
37                }
38
39                if (node->right != nullptr) {
40                    que.push(node->right);
41                }
42
43            }
44
45            res.push_back(move(currLevel));
46        }
47
48        return res;
49    }
50};