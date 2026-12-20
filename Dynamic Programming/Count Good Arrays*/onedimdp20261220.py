class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9+7
        dp = [0]*(max(nums)+2)
        for j in range(1, nums[0]+1): # 初始化第一行，对所有元素值1<=x<=nums[i]的都初始化为1
            dp[j] = 1
        for i in range(1, len(nums)): # 遍历所有的位置
            new_dp = [0]*(max(nums)+2) 
            for j in range(1, nums[i]+1): # 遍历所有可能的元素值
                new_dp[j] = (dp[j-1]+dp[j]+dp[j+1])%MOD # 必须要使用新的dp，避免互相影响
            dp = new_dp
        return sum(dp)%MOD