# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right 

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return root     
        def find(_cur, old):
            if key < _cur.val:
                if _cur.left is not None:
                    return find(_cur.left, _cur)
                else:
                    return None, None
            elif key > _cur.val:
                if _cur.right is not None:
                    return find(_cur.right, _cur)
                else:
                    return None, None
            else:
                return _cur, old

        match, prev = find(root, None)
        if match is None:
            return root

        if match.left is None:
            replacement = match.right
        elif match.right is None:
            replacement = match.left
        else:
            replacement = match.right
            leftmost = replacement
            while leftmost.left is not None:
                leftmost = leftmost.left
            leftmost.left = match.left

        if prev is None:
            return replacement

        if prev.left is match:
            prev.left = replacement
        else:
            prev.right = replacement

        return root
