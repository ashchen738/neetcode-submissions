class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxEatingSpeed = max(piles)
        # search space is [1, maxEatingSpeed]

        left = 1
        right = maxEatingSpeed
        result = maxEatingSpeed
        while left < right:
            mid = (left + right) // 2
            i = self.hoursToEat(piles, mid)
            if i <= h:
                right = mid
                result = min(result, mid)
            elif i > h:
                left = mid + 1
        
        return result
            
    def hoursToEat(self, piles: List[int], eatingSpeed: int) -> int:
        hours = 0
        for pile in piles:
            hours += math.ceil(float(pile) / eatingSpeed)
        return hours