class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res=[]
        def backtrack(idx,rem,path):
            if rem==0:
                res.append(list(path))
                return 
            for i in range(idx,len(candidates)):
                if candidates[i]>rem:
                    break 
                path.append(candidates[i])
                backtrack(i,rem-candidates[i],path)
                path.pop()
        backtrack(0,target,[])
        return res