"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        # traverse and create a dict of nodes, connecting on the go
        dic = dict()
        queue = [node]
        is_visited = set()
        while len(queue):
            curr_node = queue.pop(0)
            if curr_node.val in is_visited:
                continue
            if curr_node.val not in dic:
                #print('add',curr_node.val)
                dic[curr_node.val] = Node(val=curr_node.val)
            is_visited.add(curr_node.val)
            # we collect neighbors
            neighbors = []
            for curr_neighbor in curr_node.neighbors:
                if curr_neighbor.val not in dic:
                    #print('add nei',curr_neighbor.val)
                    dic[curr_neighbor.val] = Node(val=curr_neighbor.val)
                neighbors.append( dic[curr_neighbor.val] )
            queue += curr_node.neighbors
            # update with neighbors
            dic[curr_node.val].neighbors = neighbors
        #print(dic)
        return dic[node.val]
            