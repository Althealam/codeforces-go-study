# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数：当前节点，当前节点的父节点，当前节点的祖父节点
# 2. 返回值及含义：空
# 3. 终止条件
# - 如果当前节点为空节点，则直接返回
# - 如果当前节点为叶子节点，则正常判断
# 4. 单层递归的逻辑
# 如果祖父节点不为空，并且祖父节点为偶数，则更新全局变量res
class Solution:
    def sumEvenGrandparent(self, root: TreeNode | None) -> int:
        res = 0
        def dfs(node, father, gradfather):
            nonlocal res
            if not node:
                return 
            if gradfather is not None:
                if gradfather.val%2==0:
                    res+=node.val
            dfs(node.left, node, father)
            dfs(node.right, node, father)
        dfs(root, None, None)
        return res
