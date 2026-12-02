class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        best = 0

        while r > l:
            lowest = min(heights[l], heights[r])
            distance = r - l
            curvol = distance * lowest
            best = max(best, curvol)

            if heights[r] > heights[l]:
                l += 1
            elif heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
        
        return best