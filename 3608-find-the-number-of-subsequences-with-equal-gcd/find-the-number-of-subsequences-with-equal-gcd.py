class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        MOD=10**9+7
        max_val=max(nums)
        dp=[[0]*(max_val+1) for i in range(max_val+1)]
        dp[0][0]=1
        import math
        for x in nums:
            next_dp=[row[:] for row in dp]
            for g1 in range(max_val+1):
                for g2 in range(max_val+1):
                    if dp[g1][g2]==0:
                        continue
                    ng1=math.gcd(g1,x)
                    next_dp[ng1][g2]=(next_dp[ng1][g2]+dp[g1][g2])%MOD
                    ng2=math.gcd(g2,x)
                    next_dp[g1][ng2]=(next_dp[g1][ng2]+dp[g1][g2])%MOD
            dp=next_dp
        ans=0
        for g in range(1,max_val+1):
            ans=(ans+dp[g][g])%MOD
        return ans