class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        currMax=currMin=best=nums[0]
        for n in nums[1:]:
            choices=[n,currMax*n,currMin*n]
            currMax=max(choices)
            currMin=min(choices)
            best=max(best,currMax)
        
        return best
        

