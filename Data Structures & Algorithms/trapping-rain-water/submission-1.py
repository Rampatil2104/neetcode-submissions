class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        maxL = height[0]
        maxR = height[n-1]
        area =0
        l,r = 0,n-1
        # min(maxL,maxR)-height[l or r]
        while(l<r):
            if(maxL<=maxR):
                l = l+1
                maxL = max(maxL,height[l])
                area+= maxL-height[l]
            else:
                r = r-1
                maxR = max(maxR,height[r])
                area+=maxR-height[r]
        return area