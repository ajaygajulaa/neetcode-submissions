class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        mini = prices[0]
        maxi = 0

        for i in range(1,len(prices)):
            

            if prices[i] >= mini:
                maxi = max(maxi, prices[i])
                # print("maxi",maxi)
                sumi = maxi-mini
                profit = max(sumi,profit)
            else:
                maxi = prices[i]
                mini = min(mini,prices[i])
                # print(mini)
        return profit
        
        