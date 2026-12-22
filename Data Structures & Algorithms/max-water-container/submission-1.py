class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end =  0, len(heights)-1
        m = min(heights[start], heights[end]) * (end-start)
        while start < end:
            if heights[end] < heights[start]:
                end -= 1
            else:
                start +=1
            newarr = min(heights[start], heights[end]) * (end-start)
            m = max(m, newarr)
        return m
