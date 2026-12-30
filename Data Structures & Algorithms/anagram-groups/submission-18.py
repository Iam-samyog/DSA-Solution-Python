class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Group Anagrams
        #expedia Group Internship 
        # problem solving section

        result=defaultdict(list)

        for s in strs: #0(N)
            count=[0]*26
            for c in s:
                count[ord(c)-ord('a')]+=1
            
            result[tuple(count)].append(s)
        
        return list(result.values())