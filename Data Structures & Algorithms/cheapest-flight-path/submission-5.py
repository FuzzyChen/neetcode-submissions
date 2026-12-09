class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = collections.defaultdict(list)
        for s,des,cost in flights:
            adj[s].append((cost,des))
        
        minHeap = [(0,src,0)] # cost, dst, flights taken
        best = [[float("inf")]*(k+2) for _ in range(n)]
        best[src][0] = 0
        while minHeap:
            cost,city,flightsTaken = heapq.heappop(minHeap)
            if city == dst:
                return cost
            if flightsTaken == k+1:
                continue
            for nextCost,nextCity in adj[city]:
                newCost = cost+nextCost
                if newCost < best[nextCity][flightsTaken+1]:
                    best[nextCity][flightsTaken+1]= newCost
                    heapq.heappush(minHeap,(newCost,nextCity,flightsTaken+1))
        
        return -1