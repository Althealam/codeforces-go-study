# 时间复杂度：
# 1. 初始化：O(1)
# 2. 二分查找：O(logn)
# 时间复杂度：O(n+Llogn)，n=len(s), L=words中所有单词的总长度
# 空间复杂度：O(n)
class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        positions = defaultdict(list)
        for i in range(len(s)): # positions[ch]表示字符ch在字符串s中出现的全部下标
            positions[s[i]].append(i)
        ans = 0 # 用来记录是子序列的子串的数量
        for word in words: # 判断word是否是子序列
            prev = -1 
            # prev=原字符串s中的下标，是上一个字符的下标
            matched = True # 当前单词是否完整匹配
            for ch in word: # 遍历word的每个字符
                indices = positions[ch] 
                j = self.binary_search(indices, prev) # 获取第一个大于prev的值
                # binary search返回的是索引
                # j是位置列表内的下标
                if j==len(indices):
                    matched = False
                    break
                # 更新为匹配字符在原字符串s中的下标
                prev = indices[j] # 获取当前匹配到的字符
            if matched:
                ans+=1
        return ans
    
    def binary_search(self, indices, prev):
        left, right = 0, len(indices)
        while left<right:
            mid = (left+right)//2
            if indices[mid]>prev:
                right = mid
            else:
                left = mid+1
        return left