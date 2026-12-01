class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        //sorting and getting the answer
        //sort(nums.begin(),nums.end());
        map<int,int>mpp;
        for(auto it:nums){
            mpp[it]++;
            //key is no and val is count
        }
        vector<pair<int,int>>ansp;
        for(auto it:mpp){
            ansp.push_back({it.second,it.first});
        }
        sort(ansp.begin(),ansp.end());
        reverse(ansp.begin(),ansp.end());
        vector<int>res;
        for(int i =0;i<k;i++){
            res.push_back(ansp[i].second);
        }
        return res;
    }
};
