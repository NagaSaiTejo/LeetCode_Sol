import sys
from collections import defaultdict, deque
sys.setrecursionlimit(200000)
class Solution:
    def validArrangement(self,pairs:list[list[int]])->list[list[int]]:
        adj=defaultdict(deque)
        in_deg=defaultdict(int)
        out_deg=defaultdict(int)
        for u,v in pairs:
            adj[u].append(v)
            out_deg[u]+=1
            in_deg[v]+=1
        start_node=pairs[0][0]
        for node in out_deg:
            if out_deg[node]==in_deg[node]+1:
                start_node=node
                break
        path=[]
        def dfs(curr):
            while adj[curr]:
                nxt=adj[curr].popleft()
                dfs(nxt)
            path.append(curr)
        dfs(start_node)
        path.reverse()
        res=[]
        for i in range(len(path)-1):
            res.append([path[i],path[i+1]])
        return res