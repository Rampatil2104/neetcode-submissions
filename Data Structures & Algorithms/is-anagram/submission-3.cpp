class Solution {
public:
    bool isAnagram(string s, string t) {
        sort(s.begin(),s.end());  //nlogn
        sort(t.begin(),t.end());  //nlogn
        return s==t; //n
        //TC n+nlogn
        //SC O(1)
    }
};
