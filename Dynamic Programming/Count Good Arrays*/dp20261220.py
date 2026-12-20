# 统计所有合法数组的数量，则需要判断当前位置是否合法 -> 需要知道前一个位置的值

# 1. dp数组以及下标的含义：前i+1个元素构成的合法数组中，以j为结尾的方案数量
# 2. dp的状态转移：dp[i][j] = dp[i-1][j]+dp[i-1][j-1]+dp[i-1][j+1] -> 当最后一个元素为j的时候，前面一个元素只有可能是j-1, j, j+1
# 3. 初始化：
# - j = max(nums), i = len(nums) -> 初始化行和列，注意列数需要初始化为max(nums)+2
# - dp[0][j] = 1 if 1<=j<=nums[0]
# - dp[i][0]不用初始化，因为对j的元素要求为1<=x<=nums[i]，因此不可能为0
# 4. 遍历顺序：先遍历所有的元素，再遍历所有可能的元素值

# 一维dp
# 为什么可以转换为一维的：dp[i][j]只需要前面一行的数据，不需要前面2、3行的数据，因此只要存储前面一行的数据即可
# 1. dp数组以及下标的含义：处理完当前位置后，以j为结尾的方案的数量
# 2. dp的状态转移方程：
# dp[j] = dp[j-1]+dp[j]+dp[j+1]
# 3. 初始化：
# - j = max(nums)+1 -> 列的数量
# - dp[j] = 1 if 1<=j<=nums[0]
# 4. 遍历顺序：遍历所有可能的元素值

# 二维dp -> 发现当前行只依赖上一行 -> 使用两个一维dp数组 dp 和 dp_new，分别用来存储上一个状态和当前状态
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
        
        
        