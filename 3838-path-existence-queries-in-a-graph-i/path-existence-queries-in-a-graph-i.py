class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        parent=list(range(n))
        def find(i):
            path=[]
            while parent[i]!=i:
                path.append(i)
                i=parent[i]
            for node in path:
                parent[node]=i
            return i
        def union(i,j):
            rootI=find(i)
            rootJ=find(j)
            if rootI!=rootJ:
                parent[rootI]=rootJ
        for i in range(n-1):
            if nums[i+1]-nums[i]<=maxDiff:
                union(i,i+1)
        ans=[]
        for u,v in queries:
            ans.append(find(u)==find(v))
        return ans