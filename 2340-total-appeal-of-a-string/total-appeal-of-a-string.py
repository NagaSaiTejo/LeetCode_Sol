class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        last=[-1]*26
        ans=0
        for i,c in enumerate(s):
            char_idx=ord(c)-ord('a')
            ans+=(i-last[char_idx])*(n-i)
            last[char_idx]=i
        return ans