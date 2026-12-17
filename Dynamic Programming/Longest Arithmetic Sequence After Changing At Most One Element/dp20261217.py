# 1. 枚举所有替换的元素nums[i]
# left[i]表示以nums[i]为终点的最长等差子数组的长度
# - 如果nums[i]-nums[i-1]==nums[i-1]-nums[i-2]: 表示nums[i-2], nums[i-1], nums[i]这三个数可以保持一个公差，因此可以将前面的等差段延长 => L[i] = L[i-1]+1，否则L[i]=2（表示从最近的两个数开始）
# right[i]表示以nums[i]为起点的最长等差子数组的长度
# - 如果nums[i+1]-nums[i]==nums[i+2]-nums[i+1]：表示nums[i], nums[i+1], nums[i+2]这三个数可以保持一个公差，因此可以将后面的等差段延长 => L[i] = L[i+1]+1，否则L[i] = 2（表示从最近的两个数开始）

# 2. 假设替换元素

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        left = [1]*len(nums)
        right = [1]*len(nums)
        if len(nums)<=2:
            return 2
        left[1], right[-2] = 2, 2 # 第二个元素和导数第二个元素为一个等差数组

        # 计算dp数组
        for i in range(2, len(nums)):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i] = left[i-1]+1
            else:
                left[i] = 2
        for i in range(len(nums)-3, -1, -1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i] = right[i+1]+1
            else:
                right[i] = 2
        
        ans = 0
        ans = max(left[1]+1, right[-2]+1) # 左右两侧的corner case
        for i in range(len(nums)): # 遍历所有的可以修改的点
            if i!=0 and i!=len(nums)-1:
                # 两边无法拼接起来
                if (nums[i+1]-nums[i-1])%2!=0:
                    ans = max(ans, left[i-1]+1, right[i+1]+1)
                # 两边可以拼接起来
                else:
                    # 两边的差值
                    d = (nums[i+1]-nums[i-1])//2
                    left_len = 1
                    if i>=2 and nums[i-1]-nums[i-2]==d:
                        left_len = left[i-1]
                    right_len = 1
                    if i+2<len(nums) and nums[i+2]-nums[i+1]==d:
                        right_len = right[i+1]
                    ans = max(ans, left_len+right_len+1)
        return ans




        