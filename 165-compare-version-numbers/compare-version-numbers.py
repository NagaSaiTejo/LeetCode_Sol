class Solution:
    def compareVersion(self,version1: str,version2: str) -> int:
        p1=0 
        p2=0 
        n1=len(version1)
        n2=len(version2)
        while p1<n1 or p2<n2:
            num1=0 
            while p1<n1 and version1[p1]!='.':
                num1=num1*10+int(version1[p1])
                p1+=1 
            num2=0 
            while p2<n2 and version2[p2]!='.':
                num2=num2*10+int(version2[p2])
                p2+=1 
            if num1<num2:
                return -1 
            if num1>num2:
                return 1 
            p1+=1 
            p2+=1 
        return 0