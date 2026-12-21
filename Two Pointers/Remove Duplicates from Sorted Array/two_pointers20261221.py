class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left, right = 0, 0 
        # left用来指向最后一个保留的元素
        # right用来找符合要求的元素
        cnt = 0
        while right<len(nums):
            # 判断两个元素是否不同，如果不同的话则更新数组
            if nums[left]!=nums[right]:
                left+=1
                nums[left] = nums[right]
            right+=1
        return left+1


