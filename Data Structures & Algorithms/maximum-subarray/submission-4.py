class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        #Try to use Kadanne's algorithm

        best=current=nums[0]
        for n in nums[1:]:
            current=max(n,current+n)
            best=max(current,best)
        
        return best
