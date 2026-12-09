class Solution:
    def findMin(self, nums: list[int]) -> int:
        s,e=0,len(nums)-1
        #if one part of the two half is sorted then the other will be unsorted
        # we have to find index of the first 
        while(s<e):
            mid = s+(e-s)//2
            #left part sorted
            if(nums[mid]>nums[e]):
                s  = mid+1
            else:
                #right part sorted
                e = mid
        return nums[s]


            