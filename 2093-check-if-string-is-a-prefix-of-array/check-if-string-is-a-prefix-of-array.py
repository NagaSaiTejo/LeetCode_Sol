class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        idx=0 
        n=len(s)
        for i in range(len(words)):
            w=words[i]
            m=len(w)
            if idx+m>n:
                return False 
            for j in range(m):
                if s[idx+j]!=w[j]:
                    return False 
            idx=idx+m 
            if idx==n:
                return True 
        return False 