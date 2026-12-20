# 1. dp数组以及下标的含义：前i+1个元素构成的合法数组中，以j为结尾的方案数量
# 2. dp的状态转移：dp[i][j] = dp[i-1][j]+dp[i-1][j-1]+dp[i-1][j+1] -> 当最后一个元素为j的时候，前面一个元素只有可能是j-1, j, j+1
# 3. 初始化：
# - j = max(nums), i = len(nums) -> 初始化行和列，注意列数需要初始化为max(nums)+2
# - dp[0][j] = 1 if 1<=j<=nums[0]
# - dp[i][0]不用初始化，因为对j的元素要求为1<=x<=nums[i]，因此不可能为0
# 4. 遍历顺序：先遍历所有的元素，再遍历所有可能的元素值

class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9+7
        n, m = len(nums), max(nums)
        dp = [[0]*(m+2) for _ in range(n)]
        for j in range(1, nums[0]+1): # 元素值可能为nums[0]，因此需要设置right为nums[0]+1
            dp[0][j] = 1
        for i in range(1, n): # 遍历所有的元素数量
            for j in range(1, nums[i]+1): # 遍历所有可能的元素的取值 -> 当值为nums[i]时，可能的取值为1<=x<=nums[i]
                dp[i][j] = (dp[i-1][j-1]+dp[i-1][j]+dp[i-1][j+1])%MOD 
        ans = 0
        for j in range(1, nums[-1]+1): # 遍历最后一个元素可能的取值 -> 最后一个元素的值为1<=x<=nums[-1]
            ans+=dp[-1][j]
        return ans%MOD
        
        