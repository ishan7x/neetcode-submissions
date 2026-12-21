import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = Counter(nums)
        heap = []
        for key,v in dic.items():
            heap.append([-v,key])
        heapq.heapify(heap)
        result = []
        while k:
            # print(k, heap, result)
            result.append(heapq.heappop(heap)[1])
            k-=1
        return result
        
        