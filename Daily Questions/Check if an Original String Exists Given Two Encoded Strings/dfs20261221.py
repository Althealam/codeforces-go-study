# dfs三部曲：
# 1. 递归函数的参数和返回值
# - 参数：i表示当前遍历到s1的下标，j表示当前遍历到s2的下标，diff表示s1展开长度减去s2展开长度
# - 返回值：true表示存在一种合法的解释使得两个字符串对应同一个原字符串；false则表示不存在这样的解释
# 2. 终止条件：两个字符串都遍历完成，并且diff=0，则返回true
# 3. 单层递归的逻辑
# - s1[i]是数字：展开s1[i]以及后面连续的数字（如果s1[i]是数字，展开s1[i]以及后面连续的数字，假设连续数字的下标范围是[i, r]，那么枚举k=i, i+1, ..., r，将子串s1[i, k]转换为整数x）
# - s2[j]是数字：展开s2[j]以及后面连续的数字
# - s1[i]和s2[j]都是字母
#   - d<0，用s2的一个？匹配s1[i]，递归到dfs(i+1, j, d+1)
#   - d>0，用s1的一个？匹配s2[j]，递归到dfs(i, j+1, d-1)
#   - d=0，判断s1[i]和s2[j]是否相等，如果不相等则直接返回false，否则递归dfs(i+1, j+1, 0)

# 记忆化搜索
# - 核心思想：当dfs遇到一个已经计算过的状态时，直接返回之前保存的结果，不再重复递归（dfs+缓存）
# - 做法：from functools import cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache # 避免重复访问相同的状态
        def dfs(i, j, d):
            if i==n and j==m:
                return d==0
            
            # 展开s1的数字
            if i<n and s1[i].isdigit():
                x = 0
                k = i
                while k<n and s1[k].isdigit():
                    x = x*10+int(s1[k])
                    if dfs(k+1, j, d+x):
                        return True
                    k+=1
                return False # 所有展开方式都无法匹配
            
            # 展开s2的数字
            if j<m and s2[j].isdigit():
                x = 0
                k = j
                while k<m and s2[k].isdigit():
                    x = x*10+int(s2[k])
                    if dfs(i, k+1, d-x):
                        return True
                    k+=1
                return False # 所有展开方式都无法匹配
            
            # s1[i]和s2[j]都是字母
            if d<0: # s2的一个问号和字母s1[i]匹配
                return i<n and dfs(i+1, j, d+1)
            if d>0: # s1的一个问号和s2[j]匹配
                return j<m and dfs(i, j+1, d-1)
            # 如果一个字母另一个下标越界，或者两个字母不相等，那么匹配失败，否则继续匹配
            return i<n and j<m and s1[i]==s2[j] and dfs(i+1, j+1, 0)
        return dfs(0, 0, 0)