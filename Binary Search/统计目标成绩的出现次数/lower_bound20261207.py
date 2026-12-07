#
# @lc app=leetcode.cn id=LCR 172 lang=python3
# @lcpr version=30404
#
# [LCR 172] 统计目标成绩的出现次数
#

# @lc code=start

# target出现次数 = 右边界 - 左边界
# 时间复杂度：O(logn)
# 空间复杂度：O(1)
class Solution:
    def countTarget(self, scores: List[int], target: int) -> int:
        left = self.binary_search(scores, target)
        right = self.binary_search(scores, target+1)
        return right-left

    def binary_search(self, scores, target):
        """找到第一个大于等于target的元素的位置"""
        left, right = 0, len(scores)-1
        while left<=right:
            mid = (left+right)//2
            if scores[mid] >= target:
                right = mid-1
            else:
                left = mid+1
        return left

# @lc code=end



#
# @lcpr case=start
# [2,2,3,4,4,4,5,6,6,8]\n4\n
# @lcpr case=end

#

