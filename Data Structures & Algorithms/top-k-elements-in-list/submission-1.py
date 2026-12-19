class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # naive: count and sort
        countMap = {}
        arr = []

        for n in nums:
            countMap[n] = countMap.get(n, 0) + 1
        
        for num, cnt in countMap.items():
            arr.append([cnt, num])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
            
        return res
        
