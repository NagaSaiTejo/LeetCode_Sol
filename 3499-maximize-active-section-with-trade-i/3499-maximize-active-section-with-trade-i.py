class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        t="1"+s+"1"
        runs=[]
        i=0
        while i<len(t):
            j=i
            while j<len(t) and t[j]==t[i]:
                j+=1
            runs.append((t[i],j-i))
            i=j
        max_delta=0
        for k in range(1,len(runs)-1):
            if runs[k][0]=="1":
                delta=runs[k-1][1]+runs[k+1][1]
                if delta>max_delta:
                    max_delta=delta
        return s.count("1")+max_delta