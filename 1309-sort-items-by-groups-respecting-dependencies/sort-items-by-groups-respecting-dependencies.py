class Solution:
    def sortItems(self,n:int,m:int,group:list[int],beforeItems:list[list[int]])->list[int]:
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        item_adj=[[] for _ in range(n)]
        item_indegree=[0]*n
        group_adj=[set() for _ in range(m)]
        group_indegree=[0]*m
        for i in range(n):
            curr_group=group[i]
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_indegree[i]+=1
                prev_group=group[prev]
                if prev_group!=curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group]+=1
        def get_topo(adj,indegree,nodes):
            res=[]
            total=len(nodes)
            queue=[node for node in nodes if indegree[node]==0]
            while queue:
                curr=queue.pop(0)
                res.append(curr)
                for neighbor in adj[curr]:
                    indegree[neighbor]-=1
                    if indegree[neighbor]==0:
                        queue.append(neighbor)
            return res if len(res)==total else []
        group_list=[list(s) for s in group_adj]
        group_order=get_topo(group_list,group_indegree,list(range(m)))
        if not group_order:
            return []
        item_order=get_topo(item_adj,item_indegree,list(range(n)))
        if not item_order:
            return []
        group_to_items={}
        for item in item_order:
            g=group[item]
            if g not in group_to_items:
                group_to_items[g]=[]
            group_to_items[g].append(item)
        result=[]
        for g in group_order:
            if g in group_to_items:
                result.extend(group_to_items[g])
        return result