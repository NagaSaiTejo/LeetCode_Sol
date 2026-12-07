class Solution:
    def smallestPalindrome(self, s: str) -> str:
        half=sorted(s[:len(s)//2])
        left="".join(half)
        mid=s[len(s)//2] if len(s)%2!=0 else ""
        return left+mid+left[::-1]