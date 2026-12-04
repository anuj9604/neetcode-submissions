class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_w_amt = 0
        i, j = 0, len(heights) - 1
        while i < j:
            w_amt = min(heights[i], heights[j]) * (j - i)
            max_w_amt = max(max_w_amt, w_amt)
            if heights[i] < heights[j]:
                i+=1
            else:
                j-=1
        return max_w_amt
