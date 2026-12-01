class Solution {
public:
    int characterReplacement(string s, int k) {
        //length of the window- maxfreq
        vector<int>hash(26,0);
        int n = s.size();
        int l =0;
        int r =0;
        int maxF = 0;
        int ans = 0;
        while(r<n){
            hash[s[r]-'A']++;
            maxF = max(maxF,hash[s[r]-'A']);
            if((r-l+1)-maxF<=k){
                ans = max(ans,(r-l+1));
                
            }
            else{
                hash[s[l]-'A']--;
                l++;
            }
            r++;
        }
        return ans;
    }
};
