class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        j = 0 # 指向有效数组的最后一个位置
        for i in range(len(nums)):
            if nums[i]!=nums[j]:
                j+=1
                nums[j] = nums[i]
        return j+1


