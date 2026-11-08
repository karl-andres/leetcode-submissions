// Last updated: 11/8/2026, 12:52:07 AM
1// did this to learn heapq solution as well C++ syntax (ts hurts)
2
3
4class Solution {
5public:
6    vector<int> topKFrequent(vector<int>& nums, int k) {
7        vector<int> res;
8
9        unordered_map<int, int> num_to_freq;
10        int nums_size = nums.size();
11        for (int i = 0; i < nums_size; i++) {
12            num_to_freq[nums[i]]++;
13        }
14
15        vector<tuple<int, int>> heapq;
16
17        for (auto pair : num_to_freq) {
18            tuple<int, int> freq_num = make_tuple(pair.second, pair.first);
19            heapq.push_back(freq_num);
20        }
21
22        make_heap(heapq.begin(), heapq.end());
23
24        for (int i = 0; i < k; i++) {
25            tuple<int, int> pair = heapq.front();
26            res.push_back(get<1>(pair));
27            pop_heap(heapq.begin(), heapq.end());
28            heapq.pop_back();
29        }
30
31        return res;
32        
33    }
34};