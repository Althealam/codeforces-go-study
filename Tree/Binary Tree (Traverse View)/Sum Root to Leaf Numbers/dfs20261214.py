# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# DFS三部曲
# 1. 携带参数：当前节点，当前路径的和
# 2. 返回值含义：空
# 3. 终止条件：遇到空节点则直接返回，遇到叶子节点则更新路径总和
# 4. 单层递归的逻辑
# - 更新当前路径的和
# - 遍历左右子树
# - 回溯，从当前路径和中删除当前节点的值
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        ans = 0
        def dfs(node, path_sum):
            nonlocal ans
            if not node:
                return 
            path_sum = path_sum*10+node.val
            if node.left is None and node.right is None:
                ans+=path_sum
            dfs(node.left, path_sum)
            dfs(node.right, path_sum)
            path_sum-=node.val
            path_sum//=10
        dfs(root, 0)
        return ans
        