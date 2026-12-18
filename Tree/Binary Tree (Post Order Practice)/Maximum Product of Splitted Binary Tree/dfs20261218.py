# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：以node为根节点的子树的子树和
# 1. 携带参数和返回值含义：
# - 携带参数：当前节点node
# - 返回值含义：当前子树的子树和
# 2. 终止条件：
# - 遇到空节点则直接返回0
# 3. 单层递归的逻辑
# - 递归左右子树，获取左右子树的子树和
# - 更新当前的子树和
#   - part1=leftsum+rightsum+node.val
#   - part2 = sum(nodes)-part1
# - 更新maxproduct = max(maxproduct, part1*part2)
# - 返回leftsum+rightsum+node.val

class Solution:
    def maxProduct(self, root: TreeNode | None) -> int:
        maxproduct = float('-inf')
        sum_ = 0
        def cal_sum(node):
            """
            获得以node为根节点的子树的元素和
            """
            nonlocal sum_
            if not node:
                return 0
            sum_+=node.val
            cal_sum(node.left)
            cal_sum(node.right)
        
        cal_sum(root)
        def dfs(node, cursum):
            """
            以node为根节点的子树的元素和
            """
            nonlocal maxproduct
            if not node:
                return 0
            leftsum = dfs(node.left, cursum)
            rightsum = dfs(node.right, cursum)
            part1 = leftsum+rightsum+node.val
            part2 = sum_-part1
            maxproduct = max(maxproduct, part1*part2)
            return part1
        dfs(root, 0)
        return maxproduct%(10**9+7)