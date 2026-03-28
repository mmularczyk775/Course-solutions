class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowest = prices [0]
        profit = 0


        for price in prices:
            if price < lowest:
                lowest = price
            
            new_profit = price -lowest

            if new_profit > profit:
                profit = new_profit
                print (profit)

        return profit

