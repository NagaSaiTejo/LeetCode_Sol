class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for i in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        vis=[False]*n
        ans=0
        for i in range(n):
            if not vis[i]:
                stack=[i]
                vis[i]=True
                node_count=0
                edge_sum=0
                while stack:
                    curr=stack.pop()
                    node_count+=1
                    edge_sum+=len(adj[curr])
                    for neighbor in adj[curr]:
                        if not vis[neighbor]:
                            vis[neighbor]=True
                            stack.append(neighbor)
                if edge_sum==node_count*(node_count-1):
                    ans+=1
        return ans