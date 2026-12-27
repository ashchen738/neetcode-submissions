class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # [1,7,2,5,4,25,3,6]
        n = len(heights)
        left = 0
        right = n - 1
        
        maxArea = 0
        while left < right and right >= 0 and left < n:
            currArea = (right - left) * min(heights[left], heights[right])
            maxArea = max(currArea, maxArea)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return maxArea