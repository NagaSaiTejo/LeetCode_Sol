class Solution:
    def smallestStringWithSwaps(self,s:str,pairs:list[list[int]])->str:
        n=len(s)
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
        for u,v in pairs:
            union(u,v)
        from collections import defaultdict
        root_to_indices=defaultdict(list)
        for i in range(n):
            root_to_indices[find(i)].append(i)
        res=list(s)
        for root in root_to_indices:
            indices=root_to_indices[root]
            chars=sorted([s[i] for i in indices])
            for i,c in zip(sorted(indices),chars):
                res[i]=c
        return"".join(res)