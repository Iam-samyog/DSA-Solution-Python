class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        #One way of doing it will be to use some kind of ds that avoid duplicates to store and use three loops. Start from the i+i+1+i+2==target
        #target value over here is 0
        # a+b+c=0
        # a+b=-c
        #a+b part I am using Two pointer to find it

        #Binary search/Two Pointer way of solving this thing
        # Sort the list over here
        # if the things are sorted then we could use two pointer sum to find if the current target is closer to the sum on the two pointer or not.

        nums.sort()
        res=[]
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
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
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
        
        return res