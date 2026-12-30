class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        
        #Bucket sort algorithm for this 
        count=Counter(nums)
        freq=[[] for _ in range(len(nums)+1)]


        for n,f in count.items():
            freq[f].append(n)
        
        result=[]
        for i in range(len(freq)-1,-1,-1):
            for j in freq[i]:
                result.append(j)
                if len(result)==k:
                    return result
        
        