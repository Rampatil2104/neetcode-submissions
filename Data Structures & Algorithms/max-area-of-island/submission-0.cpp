class Solution {
private:
    void dfs(vector<vector<int>>&grid,int r,int c,
            vector<vector<bool>>&vis,int& cnt,int delR[],int delC[]){
                vis[r][c] = true;
                int m = grid.size();
                int n = grid[0].size();
            for(int i=0;i<4;i++){
                int nRow = r-delR[i];
                int nCol = c-delC[i];
                if(nRow>=0 && nRow<m && nCol>=0 && nCol<n &&
                grid[nRow][nCol]==1 && vis[nRow][nCol]==false){
                    cnt++;
                    dfs(grid,nRow,nCol,vis,cnt,delR,delC);
                }
            }
            }
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int maxi =0;
        int m = grid.size();
        int n = grid[0].size();
        vector<vector<bool>>vis(m,vector<bool>(n,false));
        int delR[] = {-1,0,1,0};
        int delC[] = {0,1,0,-1};
        for(int i=0;i<m;i++){
            for(int j =0;j<n;j++){
                if(grid[i][j]==1 && vis[i][j] == false){
                    int cnt =1;
                    dfs(grid,i,j,vis,cnt,delR,delC);
                    maxi = max(cnt,maxi);
                }
            }
        }
        return maxi;
    }
};
