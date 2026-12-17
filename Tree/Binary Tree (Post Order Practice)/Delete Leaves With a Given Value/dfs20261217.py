# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：获取以node为根节点的子树的坡度
# 1. 携带参数和返回值含义：
# - 携带参数：当前节点node，当前路径和
# - 返回值含义：以node为根节点的子树的坡度
# 2. 终止条件
# - 当前节点为空时则直接返回0
# 3. 单层递归的逻辑
# - 递归左右子树，获取左右子树的路径和
# - 计算当前根节点的坡度
# - 更新坡度总和
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        res = 0
        def dfs(node, sum_):
            nonlocal res
            if not node:
                return 0
            left = dfs(node.left, sum_)
            right = dfs(node.right, sum_)
            sum_+=node.val
            sum_+=left
            sum_+=right
            res+=abs(left-right)
            return sum_
        dfs(root, 0)
        return res
