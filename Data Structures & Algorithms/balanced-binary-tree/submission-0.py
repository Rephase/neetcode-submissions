# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # keep track of balance outside
        stillBalanced = True

        # balance depends on height, so define recursive func to calculate
        def height(curr):
            if not curr:
                return 0
            
            # recursion
            left = height(curr.left)
            right = height(curr.right)

            # if left and right are more than 1 apart, it's unbalanced somewhere; store that
            if (abs(left - right) > 1): 
                # nonlocal tells Python don't define a local var; use outside one instead
                nonlocal stillBalanced 
                stillBalanced = False

            # calculate new height
            return max(left, right) + 1
        
        height(root) # find height of root, but we only care about balancing

        return stillBalanced
        
        