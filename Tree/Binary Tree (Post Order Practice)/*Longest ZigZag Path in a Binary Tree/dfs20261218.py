# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下（需要自顶向下，因为需要记录当前节点是left还是right）
# dfs三部曲
# 1. 携带参数和返回值含义
# - 携带参数：当前节点node，当前的交错路径的长度，上一个边是否是left
# - 返回值含义：以node为起点的最长交错路径的长度
# 2. 终止条件
# - 遇到空节点则直接返回
# 3. 单层递归的逻辑
# - 如果上一个边是left
#   - 递归到node.right，并且当前交错路径的长度加1
#   - 递归到node.left，并且当前交错路径长度变为1
# - 如果上一个边是right
#   - 递归到node.left，并且交错路径的长度加1
#   - 递归到node.right，并且交错路径长度变为1
# - 更新maxval
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        maxval = 0
        def dfs(node, curlen, is_left):
            nonlocal maxval
            if not node:
                return 
            if is_left:
                dfs(node.right, curlen+1, False)
                dfs(node.left, 1, True)
            else:
                dfs(node.left, curlen+1, True)
                dfs(node.right, 1, False)
            maxval = max(maxval, curlen)
        dfs(root, 0, True)
        dfs(root, 0, False)
        return maxval
            