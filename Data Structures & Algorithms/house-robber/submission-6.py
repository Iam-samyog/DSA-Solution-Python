class Solution:
    def rob(self, nums: List[int]) -> int:
        
        #In a house Robber problem

        #Skip
        #Rob the current house and continue
        
        stack=[-1]*len(nums)
        def dfs(i):
            if i>=len(nums):
                return 0
            if stack[i]!=-1:
                return stack[i]
            stack[i]=max(dfs(i+1),nums[i]+dfs(i+2))
            return stack[i]
        
        return dfs(0)
            



