class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        miny = prices[0]
        maxy = 0
        for p in prices:
            miny = min(p, miny)
            maxy = max(maxy, p-miny)
        return maxy