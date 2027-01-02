class Solution:
    def climbStairs(self, n: int) -> int:
        
              
        #0(2^n)
        #0(n)
        #
        memo={}
        def climb(i):
            if i>=n:
                return i==n
            if i in memo:
                return memo[i]

            memo[i]=climb(i+1)+climb(i+2)
            return memo[i]
        return climb(0)