# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数和返回值的含义：
# - 携带参数：当前节点，val的值
# - 返回值含义：空
# 2. 终止条件：
# 如果当前节点为空，则直接返回
# 3. 单层递归的逻辑
# - 如果val大于当前节点的值，则新建一个节点，将当前节点作为该节点的左子节点
# - 如果val小于当前节点的值：将val放在右子树上（因为val是添加到末尾的，因此一定是右子树）
class Solution:
    def insertIntoMaxTree(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def dfs(cur, val):
            if not cur:
                return TreeNode(val)
            if val>cur.val:
                new_root = TreeNode(val)
                new_root.left = cur
                return new_root
            else:
                cur.right = dfs(cur.right, val)
                return cur
        return dfs(root, val)