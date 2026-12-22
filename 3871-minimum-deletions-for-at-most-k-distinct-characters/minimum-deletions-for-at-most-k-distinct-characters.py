class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for c in s:
            freq[c]=freq.get(c,0)+1
        if len(freq)<=k:
            return 0
        counts=sorted(freq.values())
        return sum(counts[:len(counts)-k])