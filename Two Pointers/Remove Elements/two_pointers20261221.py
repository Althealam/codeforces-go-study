# 时间复杂度：O(n) 因为fast指针会一直移动到末尾
# 空间复杂度：O(1)
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        slow, fast = -1, 0
        # slow指向最后一个保留元素的位置
        while fast<len(nums):
            if nums[fast]!=val:
                slow+=1
                nums[slow] = nums[fast]
            fast+=1
        return slow+1