class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        #Brute Force alogrithm
        #In which what we can do is,
        #We can use one for loop and another for loop that iterates/starts form i+1, then we compute all the possible of it.
        #0(n^2)

        #0(n)
        #0(1)
        #Kadane's Algorthim
        #We could just store the algorithm that is already over there

        currMax=currMin=best=nums[0]

        for n in nums[1:]:
            choice=[n,currMax*n,currMin*n]
            #currMax 
            currMax=max(choice)
            currMin=min(choice)
            best=max(best,currMax)

        return best

        

