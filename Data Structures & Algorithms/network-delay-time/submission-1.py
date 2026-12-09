class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # make a edge dict node: (t,nextNode)
        edges = collections.defaultdict(list)
        for u,v,t in times:
            edges[u].append((t,v))
        
        minHeap = [(0,k)]
        # use heap to calculate the minimal time 
        # Dijkstra
        visited = set()
        time = 0
        while minHeap:
            curTime, curNode = heapq.heappop(minHeap)
            if curNode in visited:
                continue
            time = curTime
            visited.add(curNode)
            for neiTime,neiNode in edges[curNode]:
                if neiNode not in visited:
                    heapq.heappush(minHeap,(neiTime+curTime,neiNode))
        return time if len(visited) == n else -1



