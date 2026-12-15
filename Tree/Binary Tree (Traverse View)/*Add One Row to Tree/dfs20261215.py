# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数和含义：当前节点，当前深度
# 2. 返回值含义：空
# 3. 终止条件：
# - 遇到空节点则直接返回
# - 遇到深度为depth-1的节点cur，则开始创建值为val的节点
#   - 如果cur为叶子节点：直接创造两个新的节点就行
#   - 如果cur的左子树不为空，右子树为空：创建一个新的左右子节点，让左子节点连接原本的左子树
#   - 如果cur的左子树为空，右子树为空：创建一个新的左右子节点，让右子节点连接原本的右子树
# 4. 单层递归的逻辑
# 更新当前路径的深度，递归左右子树
class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth==1:
            newroot = TreeNode(val)
            newroot.left = root
            return newroot
        def dfs(cur, curdepth):
            nonlocal depth, val
            if not cur:
                return 
            curdepth+=1
            if curdepth==depth-1:
                if cur.left is None and cur.right is None:
                    cur.left = TreeNode(val)
                    cur.right = TreeNode(val)
                elif cur.left is None and cur.right is not None:
                    right = cur.right
                    cur.left = TreeNode(val)
                    cur.right = TreeNode(val)
                    cur.right.right = right
                elif cur.left is not None and cur.right is None:
                    left = cur.left
                    cur.left = TreeNode(val)
                    cur.left.left = left
                    cur.right = TreeNode(val)
                else:
                    left, right = cur.left, cur.right
                    cur.left = TreeNode(val)
                    cur.right = TreeNode(val)
                    cur.left.left = left
                    cur.right.right = right
            dfs(cur.left, curdepth)
            dfs(cur.right, curdepth)
            curdepth-=1
        dfs(root, 0)
        return root
