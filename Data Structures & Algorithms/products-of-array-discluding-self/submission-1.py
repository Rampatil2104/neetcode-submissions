class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [1]*len(nums)
        #calculate the prefix and postfix
        prev = 1
        right = 1
        for i in range(len(nums)):
            ans[i] = prev
            prev = nums[i]*prev
            #1 2 4 6
        #left product
        #ans#1 1 2 8
        #prev1 2 8 48
        for j in range(len(nums)-1,-1,-1):
             ans[j]*=right
             right *= nums[j]
        #left product * right product
        #ans    1 1 2 8
        #right      12  8
        return ans