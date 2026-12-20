# 极值=mn/mx -> 当mn=mx的时候极值=1；当mn<mx的时候极值为0 -> 当mn=mx时，该子区间对答案的贡献为1；否则为0

# 对每个子区间的元素，有0<=mn<=x<=mx，因此当mn=mx的时候该子区间的所有元素相同

# 需要找到拥有相同元素值的子区间的数量

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        sum_ = 0
        left = 0
        for right in range(len(nums)):
            if nums[left]!=nums[right]:
                left = right
            sum_+=right-left+1
        return sum_
            
        
                
                
            