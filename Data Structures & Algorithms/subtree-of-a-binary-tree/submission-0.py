# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False

        return self.isIdenticalSubTree(root, subRoot)

        
    def findMatchingNodes(self, tree1_root, target_root_value):
        matches = []

        def dfs(node):
            if not node:
                return

            if node.val == target_root_value:
                matches.append(node)
            
            dfs(node.left)
            dfs(node.right)

        dfs(tree1_root)

        return matches
        
    def sameTree(self, tree1: Optional[TreeNode], tree2: Optional[TreeNode]) -> bool:
        # Both nodes are None: reached the end of matching branches
        if not tree1 and not tree2:
            return True
        
        # Only one is None, or their values differ: not identical
        if not tree1 or not tree2 or tree1.val != tree2.val:
            return False
        
        # Both left subtrees and both right subtrees must also match
        return self.sameTree(tree1.left, tree2.left) and self.sameTree(tree1.right, tree2.right)


    def isIdenticalSubTree(self, mainRoot, subRoot):
        matches = self.findMatchingNodes(mainRoot, subRoot.val)

        if not matches:
            return False

        for match in matches:
            if self.sameTree(match, subRoot):
                return True
        
        return False


    