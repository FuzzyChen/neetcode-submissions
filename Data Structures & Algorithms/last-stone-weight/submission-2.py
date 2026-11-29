class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)
        while len(maxHeap)>1:
            l = -heapq.heappop(maxHeap)
            s = -heapq.heappop(maxHeap)
            remain = l -s 
            if remain > 0:
                heapq.heappush(maxHeap,-remain)
        if maxHeap:
            return -maxHeap[0]
        return 0