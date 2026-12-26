class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        #Container with Most water
        #Basically try to find out the area maximum areas between the bar graphs

        l,r=0,len(heights)-1
        area=0
        while l<r:
            
            width=r-l
            min_height=min(heights[l],heights[r])
            area=max(area,width*min_height)
            
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        
        return area

            
