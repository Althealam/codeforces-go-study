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
        # 哈希表
        mappings_hash = defaultdict(set)
        for old, new in mappings: # time: O(q)
            mappings_hash[old].add(new)
        
        # 枚举s中所有可能的起点
        for start in range(len(s)-len(sub)+1):  # time: O(n-m+1)
            if s[start]==sub[0] or s[start] in mappings_hash[sub[0]]: # 找到了和sub第一个位置相同的
                i = start+1 # 用来记录s中的位置
                j = 1 # 用来记录sub中的位置
                while j<len(sub): # 用来遍历sub的所有字符 # time: O(m)
                    if s[i] == sub[j] or s[i] in mappings_hash[sub[j]]:
                        i+=1
                        j+=1
                    else:
                        break
                if j==len(sub):
                    return True
            else: # s和sub的第一个位置无法匹配，则跳过
                continue
        return False
                