# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        tracked = []
        def traverse(cur):
            if cur is None:
                return cur
            traverse(cur.left)
            tracked.append(cur.val)
            traverse(cur.right)
        traverse(root)
        return tracked
