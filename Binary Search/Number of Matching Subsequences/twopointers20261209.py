# 时间复杂度：O(mn)
# 空间复杂度：O(1)
class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        ans = 0
        for word in words:
            i, j = 0, 0
            while i<len(s) and j<len(word):
                if s[i]==word[j]:
                    j+=1
                i+=1
            if j==len(word):
                ans+=1
        return ans
            