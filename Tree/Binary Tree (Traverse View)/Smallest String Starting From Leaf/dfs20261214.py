# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 字典序的比较可以直接利用Python的字符串比较运算符完成
# 字典序：英文字典中单词的排列顺序（比如s1=abc, s2=abd, s1<s2是true）
# 如何将数字转换为英文：chr(node.val)+ord('a')

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数：当前节点，当前路径
# 2. 返回值及含义：空
# 3. 终止条件：
# - 当前节点为空时，则直接返回空
# - 当前节点为叶子节点时，则判断当前路径的字典序是否小于当前的全局结果，如果是的话则更新
# 4. 单层递归的逻辑
# 将当前节点的字符值加入到当前路径中
class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        res = None
        def dfs(node, curpath):
            nonlocal res
            if not node:
                return 
            curpath.append(chr(node.val+ord('a')))
            if node.left is None and node.right is None:
                cur_path = "".join(curpath[::-1])
                if res is None or cur_path<res:
                    res = cur_path
            dfs(node.left, curpath)
            dfs(node.right, curpath)
            curpath.pop()
        dfs(root, [])
        return res
        