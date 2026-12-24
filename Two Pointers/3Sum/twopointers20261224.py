class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans = []
        for i in range(len(nums)):
            left, right = i+1, len(nums)-1
            if nums[i]>0: # 如果nums[i]大于0，那么nums[left], nums[right]一定都大于0
                break
            if i>0 and nums[i]==nums[i-1]:
                continue
            while left<right:
                sum_ = nums[left]+nums[right]+nums[i]
                if sum_==0:
                    ans.append([nums[i], nums[left], nums[right]])
                    while left<right and nums[left]==nums[left+1]:
                        left+=1
                    while left<right and nums[right]==nums[right-1]:
                        right-=1                
                    left+=1
                    right-=1
                elif sum_>0:
                    right-=1
                else:
                    left+=1
        return ans