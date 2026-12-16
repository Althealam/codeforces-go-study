# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def allPossibleFBT(self, n: int) -> list[TreeNode | None]:
        def dfs(n): 
            """给定节点数为m，有几种可能的真二叉树"""
            if n==1:
                return [TreeNode(0)]
            if n%2==0:
                return []
            ans = []
            # 枚举所有的左子树的节点数量
            for l in range(1, n, 2):
                r = n-1-l # 右子树的节点数量

                # 递归得到所有可能的左右子树
                left_trees = dfs(l)
                right_trees = dfs(r)

                # 枚举所有可能的左右子树的组合
                for left in left_trees:
                    for right in right_trees:
                        root = TreeNode(0)
                        root.left = left
                        root.right = right
                        ans.append(root)
            return ans
        return dfs(n)
