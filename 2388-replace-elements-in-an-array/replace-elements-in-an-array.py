class Solution:
    def arrayChange(self,nums:list[int],operations:list[list[int]])->list[int]:
        valToIdx={val:i for i,val in enumerate(nums)}
        for val,newVal in operations:
            idx=valToIdx[val]
            nums[idx]=newVal
            valToIdx[newVal]=idx
            del valToIdx[val]
        return nums