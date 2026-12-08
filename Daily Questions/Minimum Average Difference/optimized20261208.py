# 时间复杂度：O(n)
# 空间复杂度：O(1)
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        left_sum = 0
        min_ind = 0
        min_diff = float('inf')
        n = len(nums)
        for i in range(len(nums)):
            left_sum+=nums[i]
            term1 = left_sum//(i+1)
            if i==n-1:
                term2 = 0
            else:
                term2 = (total-left_sum)//(n-i-1)
            diff = abs(term1-term2)
            if diff<min_diff:
                min_diff = diff
                min_ind = i
        return min_ind
        