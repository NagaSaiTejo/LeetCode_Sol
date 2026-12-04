class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        import bisect
        sorted_nodes=sorted(range(n),key=lambda x:nums[x])
        pos=[0]*n
        for i in range(n):
            pos[sorted_nodes[i]]=i
        sorted_vals=[nums[i] for i in sorted_nodes]
        
        max_jump_right=[0]*n
        max_jump_left=[0]*n
        for i in range(n):
            target_right=sorted_vals[i]+maxDiff
            idx_right=bisect.bisect_right(sorted_vals,target_right)-1
            max_jump_right[i]=idx_right
            
            target_left=sorted_vals[i]-maxDiff
            idx_left=bisect.bisect_left(sorted_vals,target_left)
            max_jump_left[i]=idx_left
            
        LOG=18
        up=[[0]*n for _ in range(LOG)]
        down=[[0]*n for _ in range(LOG)]
        
        for i in range(n):
            up[0][i]=max_jump_right[i]
            down[0][i]=max_jump_left[i]
            
        for k in range(1,LOG):
            for i in range(n):
                up[k][i]=up[k-1][up[k-1][i]]
                down[k][i]=down[k-1][down[k-1][i]]
                
        ans=[]
        for u,v in queries:
            pu,pv=pos[u],pos[v]
            if pu==pv:
                ans.append(0)
                continue
            if pu<pv:
                curr=pu
                steps=0
                if max_jump_right[pu]==pu:
                    ans.append(-1)
                    continue
                for k in range(LOG-1,-1,-1):
                    if up[k][curr]<pv:
                        curr=up[k][curr]
                        steps+=1<<k
                if max_jump_right[curr]>=pv:
                    ans.append(steps+1)
                else:
                    ans.append(-1)
            else:
                curr=pu
                steps=0
                if max_jump_left[pu]==pu:
                    ans.append(-1)
                    continue
                for k in range(LOG-1,-1,-1):
                    if down[k][curr]>pv:
                        curr=down[k][curr]
                        steps+=1<<k
                if max_jump_left[curr]<=pv:
                    ans.append(steps+1)
                else:
                    ans.append(-1)
        return ans