class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        counts={}
        for i in nums1:
            counts[i]=counts.get(i,0)+1 
        res=[]
        for j in nums2:
            if j in counts and counts[j]>0:
                res.append(j)
                counts[j]-=1 
        return res