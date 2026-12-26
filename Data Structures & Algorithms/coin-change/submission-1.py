class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        #Consider every element is going to be beyound our reach

        memo={}
        def dfs(amount):
            #base case
            if amount==0:
                return 0
            
            if amount in memo:
                return memo[amount]
            res=float("inf")
            for coin in coins:
                if amount-coin>=0:
                    res=min(res,1+dfs(amount-coin))
            
            memo[amount]=res
            return memo[amount]
        
        minCoins=dfs(amount)

        return -1 if minCoins==float("inf") else minCoins
            
