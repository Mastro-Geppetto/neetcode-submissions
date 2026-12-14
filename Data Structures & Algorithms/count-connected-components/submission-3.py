class Solution:
    def __init__(self) -> None:
        self.nodes = None
    def find(self, node_id):
        if self.nodes[node_id] != node_id:
            self.nodes[node_id] = self.find(self.nodes[node_id])
        return self.nodes[node_id]
    def union(self, left, right):
        # find root nodes
        left_node_id = self.find(self.nodes[left])
        right_node_id = self.find(self.nodes[right])
        # select new root node
        min_node_id = min(left_node_id, right_node_id)
        # update roots
        self.nodes[left_node_id] = min_node_id
        self.nodes[right_node_id]= min_node_id

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # all nodes self reference i.e. are their own root
        self.nodes = [i for i in range(n)]
        # now we link
        for left,right in edges:
            self.union(left,right)
        # we now count cluster
        # any node which has its own node id is root node
        uniq_node_count = 0
        for id in range(n):
            if self.nodes[id] == id:
                uniq_node_count += 1
        return uniq_node_count