class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # Three Sum problem can be solved in a very good way
        nums.sort()
        res=[]
        for i in range(len(nums)):
            if i>0 and nums[i-1]==nums[i]:
                continue
            
            l,r=i+1,len(nums)-1
            target=-nums[i]
            while l<r:
                currSum=nums[l]+nums[r]
                if currSum<target:
                    l+=1
                elif currSum>target:
                    r-=1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l-1]==nums[l]:
                        l+=1
        
        return res
