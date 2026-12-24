class Solution:
    def multiply(self,num1:str,num2:str)->str:
        if num1=="0" or num2=="0":
            return "0"
        n1=len(num1)
        n2=len(num2)
        pos=[0]*(n1+n2)
        for i in range(n1-1,-1,-1):
            for j in range(n2-1,-1,-1):
                mul=int(num1[i])*int(num2[j])
                p1=i+j 
                p2=i+j+1 
                total=mul+pos[p2]
                pos[p2]=total%10 
                pos[p1]+=total//10 
        ans="".join(map(str,pos))
        return ans.lstrip("0")