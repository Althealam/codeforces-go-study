class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map = {}
        for i in range(len(nums)):
            if target-nums[i] in hash_map:
                return [i, hash_map[target-nums[i]]]
            else:
                hash_map[nums[i]] = i