from bisect import bisect_left,bisect_right
import math

class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        n=len(s)
        total_ones=s.count('1')
        segs=[]
        i=0
        while i<n:
            j=i
            while j<n and s[j]==s[i]:
                j+=1
            segs.append((s[i],i,j-1))
            i=j
        ones_indices=[]
        for idx in range(len(segs)):
            if segs[idx][0]=='1':
                ones_indices.append(idx)
        if not ones_indices:
            return [total_ones]*len(queries)
        m=len(ones_indices)
        starts=[segs[idx][1] for idx in ones_indices]
        ends=[segs[idx][2] for idx in ones_indices]
        vals=[0]*m
        for k in range(m):
            idx=ones_indices[k]
            val_l=segs[idx-1][2]-segs[idx-1][1]+1 if idx>0 else 0
            val_r=segs[idx+1][2]-segs[idx+1][1]+1 if idx+1<len(segs) else 0
            vals[k]=val_l+val_r
        LOG=max(1,m.bit_length())
        st=[[0]*m for _ in range(LOG)]
        st[0]=vals[:]
        for j in range(1,LOG):
            length=1<<(j-1)
            for k in range(m-(1<<j)+1):
                st[j][k]=max(st[j-1][k],st[j-1][k+length])
        def query_rmq(L,R):
            if L>R:
                return 0
            length=R-L+1
            k=length.bit_length()-1
            return max(st[k][L],st[k][R-(1<<k)+1])
        ans=[]
        for l,r in queries:
            low=bisect_right(starts,l)
            high=bisect_left(ends,r)-1
            if low>high:
                ans.append(total_ones)
                continue
            max_gain=0
            seg_first=ones_indices[low]
            left_l=segs[seg_first-1][2]-max(segs[seg_first-1][1],l)+1
            if low==high:
                right_l=min(segs[seg_first+1][2],r)-segs[seg_first+1][1]+1
            else:
                right_l=segs[seg_first+1][2]-segs[seg_first+1][1]+1
            max_gain=max(max_gain,left_l+right_l)
            if high>low:
                seg_last=ones_indices[high]
                left_l2=segs[seg_last-1][2]-segs[seg_last-1][1]+1
                right_l2=min(segs[seg_last+1][2],r)-segs[seg_last+1][1]+1
                max_gain=max(max_gain,left_l2+right_l2)
            if high-low>=2:
                max_gain=max(max_gain,query_rmq(low+1,high-1))
            ans.append(total_ones+max_gain)
        return ans