# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：以node为根节点的子树的字符串
# 1. 携带参数和返回值含义：
# - 携带参数：当前节点node，当前子树的字符串
# - 返回值含义：以node为根节点的子树的字符串
# 2. 终止条件：
# - 遇到空节点则直接发哪会
# 3. 单层递归的逻辑：
# - 递归左右子树，获取左右子树的字符串
# - 更新当前子树的字符串 node.val+"("+leftstr+rightstr+")"
# - 判断leftstr和rightstr的情况
#   - 如果leftstr为""，以及rightstr为""，那么该节点上叶子节点
#   - 如果leftstr不为""，以及rightstr为""，那么加入"("+leftstr+")"
#   - 如果leftstr不为""，以及rightstr不为""，那么加入"("+leftstr+")"和"("+right+")"
#   - 如果leftstr为""，以及rightstr为""，则什么都不加入
class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        def dfs(node):
            if not node:
                return ""
            left = dfs(node.left)
            right = dfs(node.right)
            if left is "" and right is "": # 叶子节点
                return str(node.val)
            elif left is not "" and right is "":
                return str(node.val)+"("+left+")"
            elif left is "" and right is not "":
                return str(node.val)+"()"+"("+right+")"
            else:
                return str(node.val)+"("+left+")"+"("+right+")"
        return dfs(root)
        