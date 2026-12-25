# fast：负责遍历原数组，寻找符合条件的元素
# slow：指向下一个可以放置合法元素的位置
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        slow, fast = 2, 2
        # 每次循环开始时，nums[0:slow]都是一个合法数组
        # 即，其中的每个元素最多出现2次
        while fast<len(nums):
            if nums[slow-2]!=nums[fast]:
                nums[slow] = nums[fast]
                slow+=1
            fast+=1
        return slow
