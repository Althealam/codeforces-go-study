class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        ind = self.binary(piles, h)
        return ind
    
    def binary(sef, piles, h):
        left, right = 1, max(piles)
        while left<right: # [left, right]
            vs = (left+right)//2
            # (p+vs-1)//vs 是向上取整
            hour = sum((p+vs-1)//vs for p in piles)
            if hour<=h:
                right = vs # lower bound
            else:
                left = vs+1
        return left