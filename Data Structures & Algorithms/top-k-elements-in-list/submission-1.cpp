class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>mpp;
        for(auto it:nums)mpp[it]++;
        vector<pair<int,int>>ans;
        for(auto i = mpp.begin();i!=mpp.end();i++){
            ans.push_back({i->second, i->first});
        }
        sort(ans.begin(),ans.end());
        reverse(ans.begin(),ans.end());
        vector<int>res;
        for(int i =0;i<k;i++){
            res.push_back(ans[i].second);
        }
        return res;
    }
};
