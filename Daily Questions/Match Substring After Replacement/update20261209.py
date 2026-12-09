# 时间复杂度：
# 1. 构建哈希表：O(1)
# 2. 枚举所有可能的起点：O(n-m+1) n=len(s), m = len(sub)
# 3. 从每个起点匹配sub：O(m)
# 总时间复杂度：O(q+(n-m+1)m)=O(q+nm)

# 空间复杂度：
# 1. 哈希表：O(q)
# 总空间复杂度：O(q)
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        mapping = defaultdict(set)
        for p in mappings:
            mapping[p[0]].add(p[1])
        for i in range(n-m+1):
            for j in range(m):
                if s[i+j]!=sub[j] and s[i+j] not in mapping[sub[j]]:
                    break
                if j==m-1:
                    return True
        return False