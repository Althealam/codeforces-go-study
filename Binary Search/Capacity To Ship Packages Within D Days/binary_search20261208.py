class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        ind = self.binary_search(weights, days)
        return ind
    
    def binary_search(self, weights, days):
        left, right = max(weights), sum(weights)
        while left<right:
            capacity = (left+right)//2 # 当前的速度
            need_day = 1
            current_weight = 0
            for weight in weights:
                if current_weight+weight>capacity:
                    need_day+=1
                    current_weight = 0
                current_weight+=weight
            if need_day<=days:
                right = capacity
            else:
                left = capacity+1
        return left
