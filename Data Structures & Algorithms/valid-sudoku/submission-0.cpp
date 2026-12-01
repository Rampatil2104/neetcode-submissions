class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_map<int,unordered_map<char,int>>row;
        unordered_map<int,unordered_map<char,int>>col;
        unordered_map<int,unordered_map<char,int>>box;
        int n = board.size();
        int m = board[0].size();
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                char ch = board[i][j];
                if(ch!='.'){
                    int boxIndex = (i / 3) * 3 + (j / 3); 
                    if(row[i][ch]==1||col[j][ch]==1||box[boxIndex][ch]==1)return false;
                    row[i][ch]++;
                    col[j][ch]++;
                    box[boxIndex][ch]++;
                }
            } 
        }
            return true;  
    }
};
