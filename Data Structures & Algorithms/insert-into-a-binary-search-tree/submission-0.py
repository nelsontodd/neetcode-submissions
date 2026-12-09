# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            self.root = TreeNode(val=val)
            return self.root
        
        origroot = root
        def _kernel(root, val):
            if val < root.val:
                if not root.left: 
                    root.left = TreeNode(val=val)
                    return
                else:
                     _kernel(root.left, val)
            if val > root.val:
                if not root.right: 
                    root.right = TreeNode(val=val)
                    return
                else:
                    _kernel(root.right, val)
        _kernel(root, val)
        return origroot
        

        