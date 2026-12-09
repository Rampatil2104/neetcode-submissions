class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #min no k to eat all bananas 
        #search range 0,max(piles)
        s =1
        e = max(piles)
        print(e)
        ans =0
        while s<=e:
            totalh =0
            mid = s+((e-s)//2)
            for i in range(len(piles)):
                totalh += math.ceil((piles[i]) / mid)
            if totalh >h:
                s = mid+1
            else:
                ans = mid
                e = mid-1
        return ans


