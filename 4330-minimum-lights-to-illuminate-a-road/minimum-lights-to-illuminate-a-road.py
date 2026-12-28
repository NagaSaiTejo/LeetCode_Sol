class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        intervals=[]
        for i in range(n):
            if lights[i]>0:
                v=lights[i]
                intervals.append((max(0,i-v),min(n-1,i+v)))
        if not intervals:
            return (n+2)//3
        intervals.sort()
        merged=[]
        for l,r in intervals:
            if not merged or l>merged[-1][1]+1:
                merged.append([l,r])
            else:
                merged[-1][1]=max(merged[-1][1],r)
        ans=0
        prev_end=-1
        for l,r in merged:
            dark_len=l-prev_end-1
            if dark_len>0:
                ans+=(dark_len+2)//3
            prev_end=r
        dark_len=(n-1)-prev_end
        if dark_len>0:
            ans+=(dark_len+2)//3
        return ans