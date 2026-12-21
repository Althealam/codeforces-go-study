class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start = 0 # 目前找到的最长回文子串的左边界
        max_len = 0
        def expand(left, right):
            nonlocal start, max_len
            while left>=0 and right<n and s[left]==s[right]:
                # 更新最长回文子串
                if right-left+1>max_len:
                    max_len = max(max_len, right-left+1)
                    start = left
                left-=1
                right+=1
        for i in range(n):
            # 奇数长度的回文串
            expand(i, i)
            
            # 偶数长度的回文串
            expand(i, i+1)
        return s[start:start+max_len]

