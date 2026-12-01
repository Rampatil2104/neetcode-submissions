class Solution {
public:
    bool isAnagram(string s, string t) {
        int n = s.size();
        int m = t.size();
        if(n!=m)return false;
        map<int,int>mppt;
        map<int,int>mpps;
        for(int i =0;i<n;i++){
            mpps[s[i]-'a']++;
            mppt[t[i]-'a']++;
        }
        if(mpps == mppt)return true;
        return false;
    }
};
