class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        ans = ""
        j = 0
        while j<len(strs[0]):
            i = 0
            while(i<len(strs)-1):
                if j>=len(strs[i]) or j >= len(strs[i+1]):
                    return ans
                if strs[i][j] != strs[i+1][j]:
                    return ans
                else:
                    i = i+1
            ans+=strs[i][j]
            j = j+1
        return ans
            
            
