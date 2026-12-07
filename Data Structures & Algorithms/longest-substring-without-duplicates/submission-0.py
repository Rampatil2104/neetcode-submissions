class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mpp = {}
        l,r,cnt =0,0,0
        for r in range(len(s)):
            if s[r] in mpp:
                l = max(l,mpp[s[r]]+1)
            mpp[s[r]] = r
            cnt = max(cnt,r-l+1)
        return cnt


            