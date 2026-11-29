class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        result = []
        for u, v in requests:
            a = find(u)
            b = find(v)
            if a == b:
                result.append(True)
                continue 
            valid = True 
            for x, y in restrictions:
                rx = find(x)
                ry = find(y)
                if (rx == a and ry == b) or (rx == b and ry == a):
                    valid = False 
                    break 
            if valid:
                parent[a] = b 
                result.append(True)
            else:
                result.append(False)
        return result