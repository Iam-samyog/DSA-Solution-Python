class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        
        charset=set(nums)
        res=0
        for c in charset:
            if c-1 not in charset:
                curr=c

                curr_st=1
                while curr+1 in charset:
                    curr_st+=1
                    curr+=1
            
                res=max(res,curr_st)
        
        return res