from collections import defaultdict
class Solution:
    def bfs(self, graph, visited, curr):
        neighbours = graph[curr].copy()
        #print('\t', f'{curr}>>', end=' ')
        if curr in visited: # break loop
            #print('VISITED!')
            return False
        visited.add(curr)
        # remove curr's outgoing links
        graph[curr].clear()
        for neighbour in neighbours:
            # cut reverse links
            graph[neighbour].discard(curr)
            if not self.bfs(graph, visited, neighbour):
                return False
        #print(f'<<{curr}:done.')
        return True

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        No loop & all connected nodes == Valid tree
        '''
        graph = {i : set() for i in range(n)}
        for left, right in edges:
            graph[left].add( right )
            graph[right].add( left )

        # all nodes must be connected
        visited = set()
        # check
        result = self.bfs(graph, visited, 0)
        if not result:
            return False
        # check for isolated clusters
        for key,value in graph.items():
            if len(value):
                return False
        return True