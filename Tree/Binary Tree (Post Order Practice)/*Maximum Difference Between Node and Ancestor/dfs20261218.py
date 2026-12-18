# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向上
# dfs三部曲：以node为根节点的子树的节点和其祖先之间的最大差值
# 1. 携带参数和返回值：
# - 携带参数：当前节点cur，当前路径的最大值max，当前路径的最小值min
# - 返回值：空
# 2. 终止条件：
# - 遇到空节点则直接返回空
# 3. 单层递归的逻辑
# - 更新当前路径的最大值和最小值，并且更新节点和祖先的最大差值
# - 递归左右子树
class Solution:
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        max_ = float('-inf')
        def dfs(cur, maxval, minval):
            nonlocal max_
            if not cur:
                return 
            maxval = max(maxval, cur.val)
            minval = min(minval, cur.val)
            max_ = max(max_, maxval-minval)
            dfs(cur.left, maxval, minval)
            dfs(cur.right, maxval, minval)
        
        def traversal(node):
            if not node:
                return 
            traversal(node.left)
            traversal(node.right)
            dfs(node, float('-inf'), float('inf'))
        traversal(root)
        return max_

        