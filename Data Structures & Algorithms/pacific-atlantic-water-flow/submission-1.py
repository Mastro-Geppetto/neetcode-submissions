from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # ocean specific board
        atlantic, pacific = set(), set()

        # fill boundary
        # 1. top bottom rows
        for i in range(len(heights[0])):
            pacific.add(  (0,              i))
            atlantic.add( (len(heights)-1, i))
        # 2. left right columns
        for i in range(len(heights)):
            pacific.add(  (i,                 0))
            atlantic.add( (i, len(heights[0])-1))
        
        def bfs(visited):
            q = deque(visited)
            while q:
                row,col = q.popleft()
                height = heights[row][col]
                for c_row,c_col in [
                        (row-1,col), # up
                        (row,col+1), # right
                        (row+1,col), # down
                        (row,col-1)]:# left
                    # check limits
                    if c_row < 0 or c_row >= len(heights) or c_col < 0 or c_col >= len(heights[0]):
                        continue
                    # check visited
                    if (c_row,c_col) in visited: # O(1)
                        continue
                    # check height
                    if heights[c_row][c_col] >= height:
                        q.append((c_row,c_col))
                        visited.add((c_row,c_col))
        
        # bfs
        bfs(pacific)
        bfs(atlantic)
        return list(atlantic.intersection(pacific))