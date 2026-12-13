class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countMap = {}
        for elem in s:
            if elem not in countMap:
                countMap[elem] = 1
            else:
                countMap[elem] += 1
        
        for elem in t:
            if elem in countMap:
                countMap[elem] -= 1
            else:
                return False
        
        for v in countMap.values():
            if v != 0:
                return False
        
        return True


