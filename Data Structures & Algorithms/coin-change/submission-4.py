class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        #Time complexity of 0(n^t)
        #Space complexity of 0(t)
        #Coin change Problem

        #Reduce the time complexity with the help of memoization
        memo={}
        def dfs(amount):
            #base case
            if amount==0:
                return 0
            
            if amount in memo:
                return memo[amount]
            #Base case in which we are trying to solve this
            res=float("inf")
            for coin in coins:
                if amount-coin>=0:
                    res=min(res,1+dfs(amount-coin))
            
            memo[amount]=res
            return memo[amount]

        minCoin=dfs(amount)
        return -1 if minCoin==float("inf") else  minCoin