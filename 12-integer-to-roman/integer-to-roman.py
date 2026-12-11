class Solution:
    def intToRoman(self,num:int)->str:
        storeInt=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
        storeChar=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
        res=[]
        i=0
        while num>0:
            for j in range(num//storeInt[i]):
                res.append(storeChar[i])
                num-=storeInt[i]
            i+=1
        return"".join(res)