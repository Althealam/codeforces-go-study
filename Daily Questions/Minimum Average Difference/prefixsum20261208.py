# 时间复杂度：O(n)
# 空间复杂度：O(n)
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        prefix = [0]*len(nums)
        prefix[0] = nums[0]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i-1]+nums[i]
        min_ind = 0
        min_diff = float('inf')
        n = len(nums)
        for i in range(len(nums)):
            term1 = prefix[i]//(i+1)
            if i==n-1:
                term2 = 0
            else:
                term2 = (prefix[-1]-prefix[i])//(n-i-1)
            diff = abs(term1-term2)
            if diff<min_diff:
                min_diff = diff
                min_ind = i
        return min_ind
        