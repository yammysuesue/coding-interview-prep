class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf") # 正无穷大，保证第一天一定能更新
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                max_profit = max(max_profit, price - min_price)
        
        return max_profit