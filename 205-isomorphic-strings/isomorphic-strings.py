class Solution:
    def isIsomorphic(self,s:str,t:str)->bool:
        indexS=[-1]*256 
        indexT=[-1]*256 
        for i in range(len(s)):
            codeS=ord(s[i])
            codeT=ord(t[i])
            if indexS[codeS]!=indexT[codeT]:
                return False 
            indexS[codeS]=i 
            indexT[codeT]=i 
        return True