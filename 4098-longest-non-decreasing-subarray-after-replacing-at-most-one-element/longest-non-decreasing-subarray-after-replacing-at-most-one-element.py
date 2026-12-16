class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        if n<=2:
            return n
        pref=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                pref[i]=pref[i-1]+1
        suff=[1]*n
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                suff[i]=suff[i+1]+1
        ans=max(max(pref),1)
        if ans<n:
            ans+=1
        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                total=pref[i-1]+1+suff[i+1]
                if total>ans:
                    ans=total
            else:
                total=pref[i-1]+1
                if total>ans:
                    ans=total
                total=suff[i+1]+1
                if total>ans:
                    ans=total
        return ans