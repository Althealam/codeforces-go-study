# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 题目类型：自底向上
# dfs三部曲：以cur为根节点的子树的元素之和
# 1. 携带参数和返回值含义
# - 携带参数：当前遍历的节点cur，当前子树的元素之和
# - 返回值含义：以cur为根节点的子树的元素之和
# 2. 终止条件
# - 如果当前节点为空，则直接返回0
# 3. 单层递归的逻辑
# - 递归左右子树，获得左右子树的元素和
# - 获取当前子树的元素和
# - 更新元素和和出现次数
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        freq_hash = defaultdict(int)
        def dfs(cur):
            nonlocal freq_hash
            if not cur:
                return 0
            leftsum = dfs(cur.left)
            rightsum = dfs(cur.right)
            cursum = leftsum+rightsum+cur.val
            freq_hash[cursum]  = freq_hash.get(cursum, 0)+1
            return cursum
        dfs(root)
        max_freq = max(freq_hash.values())
        ans = []
        for sum_, freq in freq_hash.items():
            if freq==max_freq:
                ans.append(sum_)
        return ans
            
