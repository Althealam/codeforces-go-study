# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：获取以node为起点向子树延伸的最长同值路径
# 1. 携带参数和返回值含义：
# - 携带参数：当前节点node，当前的最长同值路径长度pathlen
# - 返回值含义：以node为起点的最长同值路径
# 2. 终止条件：
# - 如果当前节点为空，则直接返回0
# - 如果当前节点为叶子节点，则直接返回0
# 3. 单层递归的逻辑
# - 递归左右子树，获取左右子树的最长同值路径长度
# - 判断当前节点是否和左右子节点的值相同
#   - 如果相同的话，则更新以当前节点为起点的最长同值路径 -> 更新leftval和rightval
#   - 如果不同的话，则不更新
# - 返回以当前节点为起点的最长同值路径：leftval和rightval的其中一个

class Solution:
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        maxlen = 0
        def dfs(node, pathlen):
            nonlocal maxlen
            if not node:
                return 0
            if node.left is None and node.right is None:
                return 0
            left_pathlen = dfs(node.left, pathlen)
            right_pathlen = dfs(node.right, pathlen)
            leftval, rightval = 0, 0
            if node.left and node.val==node.left.val:
                leftval = left_pathlen+1
            if node.right and node.val==node.right.val:
                rightval = right_pathlen+1
            maxlen = max(maxlen, leftval+rightval)
            return max(leftval, rightval) 
        dfs(root, 0)
        return maxlen
        
      