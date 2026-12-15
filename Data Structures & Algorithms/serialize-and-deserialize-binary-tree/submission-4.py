# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        '''
        Faster solution using BFS
        '''
        if not root:
            return ''
        # insert 'n' for null
        tree = str(root.val)
        queue = [root]
        while queue:
            curr = queue.pop(0)
            left,right = curr.left, curr.right
            # insert
            if left:
                tree += ',' + str(left.val)
                queue.append(left)
            else:
                tree += ',n'
            if right:
                tree += ',' + str(right.val)
                queue.append(right)
            else:
                tree += ',n'
            #print(f'{curr.val}:{tree}')
        return tree
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        #print(data)
        if not data:
            return None
        tree = data.split(',')
        idx = 0
        root = TreeNode(val=int(tree[0]))
        queue = [root]
        while queue:
            curr = queue.pop(0)
            left,right=tree[idx+1], tree[idx+2]
            if left != 'n':
                curr.left = TreeNode(val=int(left))
                queue.append(curr.left)
            if right != 'n':
                curr.right = TreeNode(val=int(right))
                queue.append(curr.right)
            idx += 2
        return root