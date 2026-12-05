class Solution:

    def encode(self, strs: List[str]) -> str:
        str1 = ''
        for word in strs:
            str1 += str(len(word)) + '#' + word
        return str1
            
    def decode(self, s: str) -> List[str]:
        ans = []

        #. 4#Hello4#World
        # first get the cnt right
        #
        i =0
        temp = []
        while i< len(s):
            j = i
            while s[j]!='#':
                j+=1
            cnt = int(s[i:j])
            i = j+1
            j = i+cnt
            ans.append(s[i:j])
            i = j
        return ans
            




