import math 
class Solution:
    def nthUglyNumber(self,n:int,a:int,b:int,c:int)->int:
        ab=math.lcm(a,b)
        bc=math.lcm(b,c)
        ac=math.lcm(a,c)
        abc=math.lcm(a,bc)
        def count(x):
            return x//a+x//b+x//c-x//ab-x//bc-x//ac+x//abc 
        low=1 
        high=2*10**9 
        ans=high 
        while low<=high:
            mid=(low+high)//2
            if count(mid)>=n:
                ans=mid 
                high=mid-1 
            else:
                low=mid+1 
        return ans