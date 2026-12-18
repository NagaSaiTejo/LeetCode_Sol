class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n=len(word1)
        m=len(word2)
        suf=[0]*(n+1)
        for i in range(n-1,-1,-1):
            cur=suf[i+1]
            if cur<m and word1[i]==word2[m-1-cur]:
                cur+=1
            suf[i]=cur
        res=[]
        j=0
        used=False
        for i in range(n):
            if j==m:
                break
            if word1[i]==word2[j]:
                res.append(i)
                j+=1
            elif not used and suf[i+1]>=m-j-1:
                res.append(i)
                j+=1
                used=True
        if j==m:
            return res
        return []