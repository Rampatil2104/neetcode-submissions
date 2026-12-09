class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # we have to find the target or value just before target
        # we'll store the mid and keep updating it till we get target or the min will be the ans
        s,e = 0,len(nums)-1
        ans = len(nums)
        while(s<=e):
            mid = (s+(e-s)//2)
            if(nums[mid]>=target):
                ans = mid
                e = mid-1
            else:
                s = mid+1
        return ans