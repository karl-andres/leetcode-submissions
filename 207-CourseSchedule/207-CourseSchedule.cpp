// Last updated: 11/7/2026, 7:46:56 PM
1#include <unordered_set>
2#include <unordered_map>
3#include <vector>
4using namespace std;
5
6class Solution {
7public:
8    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
9        unordered_map<int, vector<int>> adj_list;
10        unordered_set<int> visiting;
11        unordered_set<int> safe;
12        // build adj list
13        int num_prereq = prerequisites.size();
14        for (int i = 0; i < num_prereq; i++) {
15            adj_list[prerequisites[i][0]].push_back(prerequisites[i][1]);
16        }
17
18        for (const auto& pair : adj_list) {
19            int x = pair.first;
20            if (!this->dfs(x, visiting, adj_list, safe)) {
21                return false;
22            }
23        }
24        return true;
25    }
26
27    bool dfs(int node, unordered_set<int>& visiting, const unordered_map<int, vector<int>>& adj_list, unordered_set<int>& safe) {
28        if (visiting.count(node)) {
29            return false;
30        }
31        if (safe.count(node)) {
32            return true;
33        }
34
35        visiting.insert(node);
36
37        auto it = adj_list.find(node);
38        if (it != adj_list.end()) {
39            for (int neighbor : it->second) { 
40                if (!dfs(neighbor, visiting, adj_list, safe)) return false;
41            }
42        }
43
44        safe.insert(node);
45        visiting.erase(node);
46
47        return true;
48    }
49};