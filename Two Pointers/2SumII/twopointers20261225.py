# left为有效数组的左边界，right为有效数组的右边界
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers)-1
        while left<right:
            sum_ = numbers[left]+numbers[right]
            if sum_>target:
                right-=1
            elif sum_<target:
                left+=1
            else:
                return [left+1, right+1]

        