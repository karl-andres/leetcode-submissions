// Last updated: 11/10/2026, 6:28:41 PM
class Solution {
private:
    void dfs(int cur, const vector<vector<int>>& towns, vector<bool>& visited){
        visited[cur] = true;
        for(int i = 0; i < towns.size(); ++i){
            if (towns[cur][i] == 1 && !visited[i]){
                dfs(i, towns, visited);
            };
        }
    }
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int c = 0;
        vector <bool> visited(isConnected.size(), false);
        for(int i = 0; i < isConnected.size(); ++i){
            if (!visited[i]){
                dfs(i, isConnected, visited);
                ++c;
            }
        }
        return c;
    }
};