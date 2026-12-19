import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        minHeap = []
        for num, cnt in counts.items():
            heapq.heappush(minHeap, [cnt, num])
            if len(minHeap) > k:
                heapq.heappop(minHeap)

        res = []
        while len(minHeap):
            res.append(heapq.heappop(minHeap)[1])
        return res
