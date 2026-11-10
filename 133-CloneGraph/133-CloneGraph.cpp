// Last updated: 11/10/2026, 4:03:26 PM
1/*
2// Definition for a Node.
3class Node {
4public:
5    int val;
6    vector<Node*> neighbors;
7    Node() {
8        val = 0;
9        neighbors = vector<Node*>();
10    }
11    Node(int _val) {
12        val = _val;
13        neighbors = vector<Node*>();
14    }
15    Node(int _val, vector<Node*> _neighbors) {
16        val = _val;
17        neighbors = _neighbors;
18    }
19};
20*/
21
22#include <unordered_map>
23
24class Solution {
25public:
26    Node* cloneGraph(Node* node) {
27        if (node == nullptr) {
28            return nullptr;
29        }
30
31        std::unordered_map<Node*, Node*> oldToNew;
32
33        return dfs(node, oldToNew);
34        
35    }
36
37    Node* dfs(Node* node, std::unordered_map<Node*, Node*> &oldToNew) {
38        if (oldToNew.find(node) != oldToNew.end()) {
39            return oldToNew[node];
40        }
41
42        Node* copy_node = new Node(node->val);
43
44        oldToNew[node] = copy_node;
45
46        for (int i = 0; i < node->neighbors.size(); i++) {
47            Node* neighbor = node->neighbors[i];
48            // if (oldToNew.find(neighbor) != oldToNew.end()) {
49            //     Node* neighbor_copy = oldToNew[neighbor];
50            //     neighbor_copy->neighbors.push_back(copy_node);
51            //     copy_node->neighbors.push_back(neighbor_copy);
52            //     continue;
53            // }
54            Node* neighbor_copy = this->dfs(node->neighbors[i], oldToNew);
55            copy_node->neighbors.push_back(neighbor_copy);
56        }
57
58        return oldToNew[node];
59    }
60};