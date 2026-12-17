# 枚举替换的元素是nums[i]
# 以nums[i-1]结尾的最长非递减子数组的长度，记为pre[i-1]
# 以nums[i+1]结尾的最长非递减子数组的长度，记为suf[i+1]
# 

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return len(nums)
        left = [1]*len(nums) # 以nums[i]为结尾的最长子数组的长度
        right = [1]*len(nums) # 以nums[i]为开头的最长子数组的长度
        for i in range(1, len(nums)):
            if nums[i-1]<=nums[i]:
                left[i] = left[i-1]+1
        for i in range(len(nums)-2, -1, -1):
            if nums[i]<=nums[i+1]:
                right[i] = right[i+1]+1
        ans = 0
        for i in range(len(nums)): # 枚举所有需要替换的nums[i]
            # 如果nums[i-1]<=nums[i+1]，那么可以将nums[i]替换为[nums[i-1], nums[i+1]]的任意一个元素
            # 因此最大长度为left[i-1]+right[i+1]+1
            if i!=0 and i!=len(nums)-1 and nums[i-1]<=nums[i+1]:
                ans = max(ans, right[i+1]+left[i-1]+1)
            # 如果nums[i-1]>nums[i+1]，那么可以将nums[i]拼接在nums[i-1]的后面，或者nums[i+1]的前面
            # 因此最大长度为max(left[i-1]+1, right[i+1]+1)
            elif i!=0 and i!=len(nums)-1 and nums[i-1]>nums[i+1]:
                ans = max(ans, left[i-1]+1, right[i+1]+1)
            # corner case: i=0 or i=len(nums)-1
            else:
                if i==0:
                    ans = max(ans, right[1]+1)
                else:
                    ans = max(ans, left[len(nums)-2]+1)
        return ans