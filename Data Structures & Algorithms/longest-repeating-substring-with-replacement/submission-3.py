class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mpp = {}
        ans = 0
        l,r=0,0
        maxf =0
        for r in range(len(s)):
            mpp[s[r]] =1 + mpp.get(s[r],0)
            maxf = max(maxf, mpp[s[r]])
            if((r-l+1)- maxf>k):
                mpp[s[l]]-=1
                l+=1
            ans = max((r-l+1),ans)
        return ans


