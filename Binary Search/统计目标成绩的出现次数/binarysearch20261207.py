#
# @lc app=leetcode.cn id=LCR 172 lang=python3
# @lcpr version=30404
#
# [LCR 172] 统计目标成绩的出现次数
#

# @lc code=start
class Solution:
    def countTarget(self, scores: List[int], target: int) -> int:
        if len(scores)==0:
            return 0
        ind = self.binary_search(target, scores)
        if ind==-1:
            return 0
        ans = 1
        left, right = ind, ind
        # 这部分的时间复杂度最坏为O(n)，即left和right需要搜完整个数组，因此可以通过lower bound进行优化
        while left>0 and scores[left-1]==target:
            left-=1
            ans+=1
        while right<len(scores)-1 and scores[right+1]==target:
            right+=1
            ans+=1
        return ans

    def binary_search(self, target, scores):
        left, right = 0, len(scores)-1
        while left<=right:
            mid = (left+right)//2
            if scores[mid]==target:
                return mid
            elif scores[mid]>target:
                right = mid-1
            else:
                left = mid+1
        return -1

scores = [1, 2, 3, 5, 7, 9]
target = 6
sol = Solution()
res = sol.countTarget(scores, target)
print(res)
# @lc code=end



#
# @lcpr case=start
# [2,2,3,4,4,4,5,6,6,8]\n4\n
# @lcpr case=end

#

