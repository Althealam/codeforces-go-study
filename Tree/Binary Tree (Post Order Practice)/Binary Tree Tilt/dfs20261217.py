# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：判断以cur为根节点的子树，处理后的根节点
# 1. 携带参数和返回值含义
# - 携带参数：当前节点cur，当前子树包含的1的数量
# - 返回值含义：以cur为根节点的子树，处理后的根节点
# 2. 终止条件
# - 当前节点为空，则直接返回
# - 当前节点为叶子节点，则判断是否为0，如果是的话则直接返回None，否则返回
# 3. 单层递归的逻辑
# - 递归左右子树的值
#   - 如果左右子树都为None，那么判断当前节点是否为0，如果是的话也返回None，否则返回当前节点
#   - 如果左右子树都不为None，则直接返回当前节点
class Solution:
    def pruneTree(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(cur, cnt_):
            if not cur:
                return 
            if cur.left is None and cur.right is None:
                if cur.val==0:
                    return None
            cur.left = dfs(cur.left, cnt_)
            cur.right = dfs(cur.right, cnt_)
            if cur.val==1:
                cnt_+=1
            if cur.left is None and cur.right is None:
                if cur.val==0:
                    return None
            return cur
        return dfs(root, 0)

