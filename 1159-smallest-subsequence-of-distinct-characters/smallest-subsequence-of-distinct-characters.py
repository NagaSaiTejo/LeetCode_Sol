class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last_occurrence={ch:i for i,ch in enumerate(s)}
        stack=[]
        seen=set()
        for i,ch in enumerate(s):
            if ch in seen:
                continue
            while stack and stack[-1]>ch and last_occurrence[stack[-1]]>i:
                removed=stack.pop()
                seen.remove(removed)
            stack.append(ch)
            seen.add(ch)
        return "".join(stack)