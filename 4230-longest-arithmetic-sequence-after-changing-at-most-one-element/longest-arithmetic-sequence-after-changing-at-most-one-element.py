class Solution:
    def longestArithmetic(self,nums:List[int])->int:
        n=len(nums)
        if n<=2:
            return n
        left=[1]*n
        for i in range(1,n):
            if i>=2 and nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1
            else:
                left[i]=2
        right=[1]*n
        for i in range(n-2,-1,-1):
            if i+2<n and nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i]=right[i+1]+1
            else:
                right[i]=2
        max_len=0
        for i in range(n):
            max_len=max(max_len,left[i],right[i])
        for i in range(1,n-1):
            length=2
            if i>=2:
                length=max(length,left[i-1]+1)
            if i+2<n:
                length=max(length,right[i+1]+1)
            if (nums[i+1]-nums[i-1])%2==0:
                d=(nums[i+1]-nums[i-1])//2
                l_len=left[i-1] if i>=1 and (i<2 or nums[i-1]-nums[i-2]==d) else 1
                if i==1:
                    l_len=1
                r_len=right[i+1] if i+1<n and (i+2>=n or nums[i+2]-nums[i+1]==d) else 1
                if i==n-2:
                    r_len=1
                total=1+1
                if i>=1 and nums[i]-nums[i-1]==d:
                    pass
            left_len=left[i-1] if i>=1 else 0
            right_len=right[i+1] if i+1<n else 0
            if i>=1 and i+1<n and (nums[i+1]-nums[i-1])%2==0:
                target_diff=(nums[i+1]-nums[i-1])//2
                valid_left=left[i-1] if i>=2 and nums[i-1]-nums[i-2]==target_diff else (1 if i>=1 else 0)
                valid_right=right[i+1] if i+2<n and nums[i+2]-nums[i+1]==target_diff else (1 if i+1<n else 0)
                if i==1: valid_left=1
                if i==n-2: valid_right=1
                max_len=max(max_len,valid_left+valid_right+1)
            if i>=1:
                max_len=max(max_len,left[i-1]+1)
            if i+1<n:
                max_len=max(max_len,right[i+1]+1)
        for i in range(1,n):
            max_len=max(max_len,left[i]+1 if i<n-1 else left[i])
        for i in range(n-1):
            max_len=max(max_len,right[i]+1 if i>0 else right[i])
        return min(max_len,n)