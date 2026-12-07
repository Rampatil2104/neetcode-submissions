class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        #two pointers 
        x = 0
        y = len(numbers)-1
        while x<=y:
            if ((numbers[x]+ numbers[y]) == target):
                return [x+1,y+1]
            elif ((numbers[x]+ numbers[y]) > target):
                y = y-1
            else:
                x = x+1
        return [-1,-1]