# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：判断以node为根节点的子树是否是平衡二叉树
# 1. 携带参数和返回值含义：
# - 携带参数：当前子树的根节点node
# - 返回值含义：当前子树是否是平衡二叉树，True/False
# 2. 终止条件：
# - 遇到空节点则直接返回True
# 3. 单层递归的逻辑
# - 递归左右子树，只有左右子树的返回值其一为False则返回False
# - 获取左右子树的高度
# - 判断左右子树的高度值是否超过1，超过的话则返回False，否则的话返回True
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(node):
            if not node:
                return True
            left, right = dfs(node.left), dfs(node.right)
            if left and right:
                leftheight, rightheight = self.get_height(node.left), self.get_height(node.right)
                if abs(leftheight-rightheight)>1:
                    return False
                else:
                    return True
            else:
                return False
        return dfs(root)
    
    def get_height(self, root):
        if not root:
            return 0
        return max(self.get_height(root.left), self.get_height(root.right))+1
        