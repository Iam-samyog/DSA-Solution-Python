class Solution:
    def climbStairs(self, n: int) -> int:
        
        #Two poosible outcomes 
        # Take the one step or take two step

        #Use Memoziation to solve this big headache
        stack=[-1]*n
        def dfs(i):
            if i==n:
                return 1
            if i>n:
                return 0
            if stack[i]!=-1:
                return stack[i]
            stack[i]=dfs(i+1)+dfs(i+2)
            return stack[i]
        
        return dfs(0)
            
