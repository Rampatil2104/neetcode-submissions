class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size())return false;
        map<char,int>mpp1;  //sc O(n)+O(n)
        map<char,int>mpp2;
        for(int i =0;i<s.size();i++){
            mpp1[s[i]]++;
            mpp2[t[i]]++;
        } //tc O(N)
        if(mpp1==mpp2)return true;
        return false;
    }
    //TC: O(n+n);
    //SC: O(N);
};
