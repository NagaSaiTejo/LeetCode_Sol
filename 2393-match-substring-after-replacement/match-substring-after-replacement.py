class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        valid_map=set()
        for u,v in mappings:
            valid_map.add((u,v))
        n=len(s)
        m=len(sub)
        for i in range(n-m+1):
            match=True
            for j in range(m):
                cs=s[i+j]
                csub=sub[j]
                if cs!=csub and (csub,cs) not in valid_map:
                    match=False
                    break
            if match:
                return True
        return False