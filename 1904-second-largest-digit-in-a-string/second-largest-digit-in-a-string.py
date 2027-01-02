class Solution:
    def secondHighest(self,s:str)->int:
        first=-1 
        second=-1 
        for i in s:
            if i.isdigit():
                val=int(i)
                if val>first:
                    second=first 
                    first=val 
                elif val<first and val>second:
                    second=val 
        return second