class Solution:
    def countWays(self, amount, index, coins, dp):
        if amount == 0: return 1
        if index >= len(coins):
            return 0

        if dp[index][amount] != -1:
            return dp[index][amount]
        
        # decision to not take the current coin
        not_take = self.countWays(amount, index+1, coins, dp)
        take = 0
        if coins[index] <= amount:
            take = self.countWays(amount - coins[index], index, coins, dp)
        
        dp[index][amount] = not_take + take
        return dp[index][amount]
        

    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[-1 for _ in range(amount+1)] for _ in range(len(coins))]
        res = self.countWays(amount, 0, coins, dp) 
        return res 
        