class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        freq = [[] for i in range(len(nums) + 1)]
        for n in nums:
            hashmap[n]= hashmap.get(n,0)+1
        for nums,cnt in hashmap.items():
            freq[cnt].append(nums)
        res = []

        for i in range(len(freq)-1,0,-1):
            for j in freq[i]:
                res.append(j)
                k = k-1
            if k == 0:
                return res
        return res