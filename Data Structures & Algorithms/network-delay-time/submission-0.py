import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjacency_list = {}
        distance = {}
        for i in range(1,n+1):
            adjacency_list[i] = []
            distance[i] = -1

        for ui, vi, ti in times:
            adjacency_list[ui].append( [vi,ti] )

        # a heap sorted based on distance
        minheap = [[0,k]]

        while minheap:
            # smallest distance
            vertex_distance, vertex = heapq.heappop(minheap)
            # check if visited
            if distance[vertex] != -1:
                continue
            # mark
            distance[vertex] = vertex_distance
            # insert neighbours
            for neighbour, weight in adjacency_list[vertex]:
                neighbour_distance = vertex_distance + weight
                heapq.heappush(minheap, [neighbour_distance, neighbour] )
        # find node with largest connection time
        time = 0
        print(distance)
        for vertex, v_time in distance.items():
            if v_time == -1:
                return -1
            time = max(time, v_time)
        return time