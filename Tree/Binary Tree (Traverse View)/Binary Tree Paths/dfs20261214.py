# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 1. 题目类型：自顶向下
# 2. DFS三部曲
# - 返回值含义：无
# - 携带信息：当前节点，当前路径
# - 终止条件：遇到空节点则直接返回；遇到叶子节点则将路径加入到答案数组中
# - 单层递归的逻辑：将当前节点的值加入到路径中
# 3. 时空复杂度
# 时间复杂度：最坏O(n^2)，其中n是二叉树的节点数量；平均为O(n+Lh)
# - dfs遍历整棵树：O(n)
# - 生成路径字符串：O(Lh)，其中h是当前路径的节点数，L是这棵树的叶子节点的数量
# 空间复杂度：O(h+Lh)，h是二叉树的高度
# - 递归调用栈：O(h)
# - path路径列表：O(h)
# - ans结果数组：O(Lh)
# 这道题（LeetCode 257. 二叉树的所有路径）使用 DFS + 回溯。时间复杂度方面，DFS 会访问每个节点一次，耗时 O(n)；但每到一个叶子节点，都需要通过 join() 拼接当前路径，假设树高为 h、叶子节点数量为 L，每次拼接最多需要 O(h)，因此总时间复杂度为 O(n + Lh)，最坏情况下为 O(n²)。空间复杂度方面，DFS 递归调用栈最多占用 O(h)，当前路径 path 最多保存 h 个节点，也占用 O(h)，因此辅助空间复杂度为 O(h)；如果计算保存所有路径的结果数组 ans，则还需要 O(Lh) 的空间，因此总空间复杂度为 O(h + Lh)。

class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:  
        ans = [] 
        def dfs(node, path):
            if not node:
                return 
            path.append(str(node.val))
            if node.left is None and node.right is None:
                ans.append("->".join(path))
            dfs(node.left, path)
            dfs(node.right, path)
            path.pop()
        dfs(root, [])
        return ans
        