class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        if len(strs) == 0:
            return [[""]]
        
        res = []

        dic = {}

        for s in strs:
            sorted_anagram = "".join(sorted(s))
            dic[sorted_anagram] = dic.get(sorted_anagram, [])
            dic[sorted_anagram].append(s)
            
        for value in dic.values():
            res.append(value)
        
        return res