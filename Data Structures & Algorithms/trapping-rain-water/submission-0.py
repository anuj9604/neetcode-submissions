class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        maxLeft, maxRight = [0]*n, [0]*n
        maxLeft[0], maxRight[-1] = height[0], height[-1]
        for i in range(1, n):
            maxLeft[i] = max(maxLeft[i-1], height[i])
            maxRight[(n-1)-i] = max(maxRight[n-i], height[(n-1)-i])
        res = 0
        for i in range(n):
            res += min(maxLeft[i], maxRight[i]) - height[i]
        return res
