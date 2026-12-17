# 题目类型：自底向上（当前树的状态，由左右子树决定）
# dfs三部曲：处理完以cur为根的子树后的状态
# 1. 携带参数和返回值含义：
# - 携带参数：当前节点cur
# - 返回值含义：进行处理后的节点
# 2. 终止条件：
# - 遇到空节点则直接返回
# - 遇到当前节点需要被删除的，则保留其左右子树，然后返回空节点
# 3. 单层递归的逻辑
# - 递归左右子树，获得左右子树被剪枝的状态
# - 判断当前节点是否在要被删除的节点中
# - 如果是的话，则记录其左右子树
class Solution:
    def delNodes(self, root: Optional[TreeNode], to_delete: List[int]) -> List[TreeNode]:
        to_delete_set = set(to_delete)
        ans = []
        def dfs(cur):
            if not cur:
                return
            # 先处理左右子树
            cur.left = dfs(cur.left)
            cur.right = dfs(cur.right)
            # 处理当前节点
            if cur.val in to_delete_set:
                # 哪些节点需要加入到答案数组中
                if cur.left:
                    ans.append(cur.left)
                if cur.right:
                    ans.append(cur.right)
                return None
            return cur # 当前节点不需要删除
        new_root = dfs(root)
        if new_root:
            ans.append(new_root)
        return ans
