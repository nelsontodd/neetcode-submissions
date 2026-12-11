# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        from collections import deque
        dq = deque()
        dq.append(root)
        levels = []
        while len(dq) > 0:
            level = []
            for i in range(len(dq)):
                node = dq.popleft()
                if node is None:
                    continue
                level.append(node.val)
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
            levels.append(level)
        return levels
        
            