class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}
        # create a graph
        for crs, pre in prerequisites:
            graph[crs].append(pre)
        #print(f'graph:{graph}')
        # traverse to find loop
        def bfs(graph, visited, start_node):
            #print(f'\tstart_node:{start_node}', end=' ')
            if start_node in visited:
                #print(' CYCLE!')
                return False
            if start_node not in graph:
                #print(' Empty/Finished!')
                return True
            visited.add(start_node)
            for next_node in graph[start_node]:
                if not bfs(graph, visited, next_node):
                    return False
            # backtrack
            visited.remove(start_node)
            # done with this item
            graph[start_node] = []
            #print('>>')
            return True
        # check all courses
        visited = set()
        for start_node in range(numCourses):
            #print('<<')
            if not bfs(graph, visited, start_node):
                #print(f'Failed:visited:{visited}')
                return False
        return True