class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # Djikstra Problem.  Weighted undirected graph
        adj = collections.defaultdict(list) # n1: [(dist,n2),...]
        N = len(points)
        for i in range(N):
            for j in range(i+1,N):
                dist = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
                adj[i].append((dist,j))
                adj[j].append((dist,i))
        visited = set()
        minHeap = [(0,0)]
        res = 0

        while len(visited)<N:
            # Pop the cheapest edge
            curEdge,curNode = heapq.heappop(minHeap)
            if curNode in visited:
                continue
            visited.add(curNode)
            res += curEdge
            for neiEdge,neiNode in adj[curNode]:
                # Skip already visited nodes
                if neiNode not in visited:
                    # Add the new node to the tree
                    heapq.heappush(minHeap,(neiEdge,neiNode))

        return res
            # Accumulate the edge cost
            # Push outgoing edges


