class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def helper(i,nums,combs,currSet,target,total):
            if total==target:
                combs.append(currSet[:])
                return
            if i>=len(nums) or total>target:
                return
            
            
            #choice to include it 
            currSet.append(nums[i])
            helper(i,nums,combs,currSet,target,total+nums[i])
            currSet.pop()
            #choice to not include it
            helper(i+1,nums,combs,currSet,target,total)
        
        currSet,combs=[],[]
        total=0
        helper(0,nums,combs,currSet,target,total)
        return combs

            