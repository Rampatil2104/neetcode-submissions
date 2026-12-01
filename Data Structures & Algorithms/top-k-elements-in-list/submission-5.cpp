class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>count;
        int n = nums.size();
        vector<vector<int>>freq(n+1);
        //count 
        for(auto it:nums){
            count[it]++;
        }
        for(auto entry:count){
            freq[entry.second].push_back(entry.first);
        }
        vector<int>res;
        for(int i =freq.size()-1;i>0;i--){
            for(int it:freq[i]){
                res.push_back(it);
                if(res.size()==k) return res;
            }
        }
        return res;
    }
};
