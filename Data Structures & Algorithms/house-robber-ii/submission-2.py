class Solution:
    def rob(self, nums: List[int]) -> int:
        
        

        
        #Same concept, like skip or rob the current house and jump
        #Another way is to not rob the first and last house, because both of them are adjacent in circel

        #Optimize this problem with the help of memorization

        if len(nums)==1:
            return nums[0]
        
        memo={}
        def dfs(i,end):
            if i>=end:
                return 0
            if (i,end) in memo:
                return memo[(i,end)]
            memo[(i,end)]=max(dfs(i+1,end),nums[i]+dfs(i+2,end))
            return memo[(i,end)]
        
        return max(dfs(0,len(nums)-1),dfs(1,len(nums)))