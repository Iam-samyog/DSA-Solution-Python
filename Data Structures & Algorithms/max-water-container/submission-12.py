class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        #Problem is not that complext if you look closely.
        # It is just the problem with the department

        l,r=0,len(heights)-1
        max_water=float("-inf")
        while l<r:
            height=min(heights[l],heights[r])
            width=r-l
            max_water=max(max_water,height*width)

            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        
        return max_water
