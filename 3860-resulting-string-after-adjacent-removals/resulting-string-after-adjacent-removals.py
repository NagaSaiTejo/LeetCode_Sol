class Solution:
    def resultingString(self, s: str) -> str:
        def isConsecutive(c1, c2):
            return abs(ord(c1)-ord(c2))==1 or {c1, c2}=={'a', 'z'}
        stack=[]
        for char in s:
            if stack and isConsecutive(stack[-1], char):
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)