class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        U=set(nums)
        P={x^y for x in U for y in U}
        T={p^z for p in P for z in U}
        return len(T)