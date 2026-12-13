class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_Map_anagroup = {}
        for s in strs:
            sorted_s = ''.join(sorted(s))
            if sorted_s not in ana_Map_anagroup:
                ana_Map_anagroup[sorted_s] = [s,]
            else:
                ana_Map_anagroup[sorted_s].append(s)
        
        res = [i for i in ana_Map_anagroup.values()]
        return res
        
        