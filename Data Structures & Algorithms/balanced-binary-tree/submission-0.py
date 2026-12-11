# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        gaps = []
        def getHeight(node):
            if not node:
                return 0
            if node.left is None and node.right is None:
                return 0
            if node.left is not None:
                l_h = getHeight(node.left)+1
            else:
                l_h = 0

            if node.right is not None:
                r_h = getHeight(node.right)+1
            else:
                r_h = 0
            
            if abs(r_h - l_h) > 1:
                gaps.append(False)
            else:
                gaps.append(True)

            return max(l_h, r_h)

        getHeight(root)
        return not any(list(map(lambda x: not x, gaps)))