# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数：当前节点，当前遍历到voyage的第几个元素
# 2. 返回值：True/False -> 当前节点是否能和voyage的第index个元素匹配上
# 3. 终止条件：
# - 遇到空节点，则说明已经遍历完毕，直接返回True
# - 如果当前节点和voyage的元素不同，则直接返回False
# 4. 单层递归的逻辑
# - 如果当前节点和voyage的元素相同，则开始判断当前节点的左右子节点
#   - 更新index
#   - 如果左子节点和voyage的下一个元素相同 / 左子节点为空，那么不用添加当前节点
#   - 如果右子节点和voyage的下一个元素相同，那么需要添加当前节点 -> 需要进行翻转
# - 如果当前节点和voyage的元素不同，则直接返回False
class Solution:
    def flipMatchVoyage(self, root: Optional[TreeNode], voyage: List[int]) -> List[int]:
        res = []
        index = 0  # 当前遍历到voyage的第几个元素
        def dfs(node):
            nonlocal voyage, res, index
            if not node:
                return True
            if node.val!=voyage[index]:
                return False
            index+=1
            if node.left and node.left.val!=voyage[index]:
                res.append(node.val)
                return dfs(node.right) and dfs(node.left)
            else:
                return dfs(node.left) and dfs(node.right)

        if dfs(root) and index==len(voyage):
            return res
        return [-1]
            