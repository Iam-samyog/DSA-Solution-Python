class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Group Anagrams
        #expedia Group Internship 
        # problem solving section

        result=defaultdict(list)

        for s in strs:
            key=sorted(s)
            result[tuple(key)].append(s)
        
        return list(result.values())