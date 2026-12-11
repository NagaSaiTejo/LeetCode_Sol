class Solution:
    def romanToInt(self, s: str) -> int:
        d={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        t=0 
        pv=0 
        for i in range(len(s)-1,-1,-1):
            cv=d[s[i]]
            if cv<pv:
                t-=cv 
            else:
                t+=cv 
            pv=cv 
        return t