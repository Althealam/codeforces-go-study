# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数和返回值含义
# - 携带参数：当前节点cur，当前路径和pathsum
# - 返回值含义：空
# 2. 终止条件
# - 遇到空节点则直接返回
# - 如果当前路径和pathsum==targetSum则直接更新答案值
# 3. 单层递归的逻辑
# 将当前节点的值加到路径和上
# 递归左子节点和右子节点

# dfs三部曲
# 1. 携带参数和返回值含义
# - 携带参数：当前节点
# - 返回值含义：空
# 2. 终止条件：
# - 遇到空节点则直接返回
# 3. 单层递归的逻辑
# - 在当前节点调用第一个dfs，获取以当前节点为起点的所有路径和为targetsum的子路径
# - 递归左右子节点
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        res = 0
        def dfs(cur, pathsum):
            nonlocal res
            if not cur:
                return 
            pathsum+=cur.val
            if pathsum == targetSum:
                res+=1
            dfs(cur.left, pathsum)
            dfs(cur.right, pathsum)

        def traversal(node):
            if not node:
                return 
            dfs(node, 0)
            traversal(node.left)
            traversal(node.right)
        traversal(root)
        return res 
        