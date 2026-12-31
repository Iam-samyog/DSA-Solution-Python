class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        #One of the most efficent way is to find the pivot element that is same as the one that we did before for the minimum in rotated array


        def binarysearch(l,r):
            while l<=r:
                mid=(l+r)//2
                if nums[mid]<target:
                    l=mid+1
                elif nums[mid]>target:
                    r=mid-1
                else:
                    return mid
            return -1

        l,r=0,len(nums)-1
        while l<r:
            m=(l+r)//2
            if nums[m]>nums[r]:
                l=m+1
            else:
                r=m
        
        pivot=l
        result=binarysearch(0,pivot-1)

        if result!=-1:
            return result
        else:
            return binarysearch(pivot,len(nums)-1)
            