class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxL, maxR = heights[0], heights[-1]
        l, r = 0, len(heights) - 1
        water = 0
        while l < r:
            if heights[l] < heights[r]:
                maxL = max(maxL, heights[l])
                water = max(water, maxL*(r-l))
                l += 1
            else:
                maxR = max(maxR, heights[r])
                water = max(water, maxR*(r-l))
                r -= 1
        return water




        