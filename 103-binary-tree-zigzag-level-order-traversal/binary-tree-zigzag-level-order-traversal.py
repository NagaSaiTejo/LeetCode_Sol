class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        res,q=[],collections.deque([root])
        level=0 
        while q:
            sz=len(q)
            cur=[]
            for i in range(sz):
                node=q.popleft()
                cur.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if level%2==1:
                cur.reverse()
            res.append(cur)
            level+=1 
        return res