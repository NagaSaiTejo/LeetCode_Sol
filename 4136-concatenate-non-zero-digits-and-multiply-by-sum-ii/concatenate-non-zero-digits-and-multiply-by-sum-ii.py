class Solution:
    def sumAndMultiply(self,s:str,queries:list[list[int]])->list[int]:
        mod=10**9+7
        nonzero=[]
        for i,c in enumerate(s):
            if c!='0':
                nonzero.append((i,int(c)))
        k=len(nonzero)
        pref_sum=[0]*(k+1)
        pref_val=[0]*(k+1)
        pow10=[1]*(k+1)
        for i in range(k):
            pref_sum[i+1]=pref_sum[i]+nonzero[i][1]
            pref_val[i+1]=(pref_val[i]*10+nonzero[i][1])%mod
            pow10[i+1]=(pow10[i]*10)%mod
        import bisect
        indices=[item[0] for item in nonzero]
        res=[]
        for l,r in queries:
            left_idx=bisect.bisect_left(indices,l)
            right_idx=bisect.bisect_right(indices,r)
            if left_idx>=right_idx:
                res.append(0)
                continue
            total_sum=pref_sum[right_idx]-pref_sum[left_idx]
            count=right_idx-left_idx
            x=(pref_val[right_idx]-pref_val[left_idx]*pow10[count])%mod
            res.append((x*total_sum)%mod)
        return res