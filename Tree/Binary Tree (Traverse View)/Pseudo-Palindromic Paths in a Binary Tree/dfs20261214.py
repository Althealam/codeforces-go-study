# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 回文路径：有多个count为偶数的节点，有一个count为奇数的节点
# 伪回文：233, 211, 211, 21311（no）

# 题目类型：自顶向下
# dfs三部曲
# 1. 携带参数和含义：当前节点，当前路径的哈希表
# 2. 返回值：空
# 3. 终止条件
# - 如果当前节点为空，则直接返回
# - 如果当前节点为叶子节点，则判断一下当前路径的哈希表是否满足条件，如果满足条件则更新答案值
# 4. 单层递归的逻辑
# - 将当前节点加入到路径中，更新哈希表

class Solution:
    def pseudoPalindromicPaths (self, root: TreeNode | None) -> int:
        res = 0
        def dfs(node, curpath_hash):
            nonlocal res
            if not node:
                return 
            if node.val not in curpath_hash:
                curpath_hash[node.val] = 1
            else:
                curpath_hash[node.val] += 1
            if node.left is None and node.right is None:
                if self.get_hash_num(curpath_hash)<=1:
                    res+=1
            dfs(node.left, curpath_hash)
            dfs(node.right, curpath_hash)
            if curpath_hash[node.val]==1:
                del curpath_hash[node.val]
            else:
                curpath_hash[node.val]-=1
        dfs(root, {})
        return res

    
    def get_hash_num(self, curpath_hash):
        ans = 0
        for val, freq in curpath_hash.items():
            if freq%2!=0:
                ans+=1
        return ans