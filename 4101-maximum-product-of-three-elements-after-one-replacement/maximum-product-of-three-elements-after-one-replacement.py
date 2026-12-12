class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        firstMax=0
        secondMax=0
        for x in nums:
            val=abs(x)
            if val>firstMax:
                secondMax=firstMax
                firstMax=val
            elif val>secondMax:
                secondMax=val
        return firstMax*secondMax*100000