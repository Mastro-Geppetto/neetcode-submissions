import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adjacency_list = {}
        distances = {}
        for i in range(n):
            adjacency_list[i] = []
            distances[i] = -1
        # fill adjacency List
        for s,d,w in edges:
            adjacency_list[s].append([d,w])
        
        # shortest paths : min heap (cost i.e. distance, vertex)
        minheap = [[0,src]]
        while minheap:
            # find smallest distance vertex
            vertex_distance, vertex = heapq.heappop(minheap)
            # distance check to check for visited
            if distances[vertex] != -1:
                continue
            distances[vertex] = vertex_distance
            # insert neighbours with distance of current node + weight
            for neighbour, weight in adjacency_list[vertex]:
                neighbour_distance = vertex_distance + weight
                heapq.heappush(minheap, [neighbour_distance, neighbour])
        return distances