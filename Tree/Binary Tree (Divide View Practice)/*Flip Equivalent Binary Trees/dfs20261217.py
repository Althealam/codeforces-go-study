# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲：判断以root1和root2分别为根节点的子树是否是翻转等价二叉树
# 1. 携带参数和返回值含义：
# - 携带参数：当前正在判断的root1和root2的节点
# - 返回值含义：True/False
# 2. 终止条件：
# - 如果遇到空节点，则直接返回
# - 如果root1为空&root2为空，则直接返回True；如果root1为空/root2为空，则直接返回False
# - 如果root1和root2的值不同，则直接返回False
# 3. 单层递归的逻辑
# - dfs(root1.left, root2.left)  and dfs(root1.right, root2.right)
# - dfs(root1.left, root2.right) and dfs(root1.right, root2.left)
class Solution:
    def flipEquiv(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def dfs(root1, root2):
            if root1 is None and root2 is None:
                return True
            if root1 is None or root2 is None:
                return False
            if root1.val!=root2.val:
                return False
            if dfs(root1.left, root2.left) and dfs(root1.right, root2.right):
                return True
            else:
                return dfs(root1.left, root2.right) and dfs(root1.right, root2.left)
        return dfs(root1, root2)
            
        