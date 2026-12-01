class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size())return false;
        vector<int>v(26,0);
        int n = s.size();
        int i =0;
        while(i<n){
            v[s[i]-'a']++;
            v[t[i]-'a']--;
        i++;
        }
        for(int i =0;i<26;i++){
            if(v[i]!=0)return false;
        }
        return true;
    }
};
