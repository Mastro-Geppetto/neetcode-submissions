class Tries:
    '''
    nested dict
    '''
    def __init__(self, words: List[str]) -> None:
        self.root = {}
        for word in words:
            curr_dict = self.root
            for char in word:
                if char not in curr_dict:
                    curr_dict[char] = {}
                curr_dict = curr_dict[char]
            # add end of word
            curr_dict[0] = {}

class DFS:
    def __init__(self):
        self.result = set()

    def traverse(self,
                is_visited,
                x,y,
                board,
                root, path,
                debug):
        # 1. check limits
        if (x < 0 or x >= len(board) or
            y < 0 or y >= len(board[0])):
            if debug:
                print('limits:', (x,y))
            return
        # 2. check if already is_visited
        if (x,y) in is_visited:
            if debug:
                print('visited:', (x,y), ':is_visited:', is_visited)
            return
        curr_board_char = board[x][y]
        # 3. check current board char 
        if curr_board_char not in root:
            if debug:
                print(curr_board_char,' not in tries:', root, ':(x,y):', (x,y))
            return
        # 4. add to is_visited
        is_visited.add((x,y))
        path.append(curr_board_char)
        # 5. check if its end of word
        if 0 in root[curr_board_char]:
            if debug:
                print("add!" , path, "\n")
            self.result.add("".join(path))
        # 6. check rest of the neighbours
        for i,j in [(x,y-1),(x-1,y),(x,y+1),(x+1,y)]:
            self.traverse(
                is_visited,
                i,j,
                board,
                root[curr_board_char],
                path,
                debug
            )
        # backtrack
        if debug:
            print(f"\t{curr_board_char}:{(x,y)}:backtrack!")
        path.pop()
        is_visited.discard((x,y))
                
class Solution:
    '''
    1) will create a tries of given words
    2) now in 1 dfs we will find all matching words
    '''
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        tries = Tries(words)
        #print(tries.root)
        dfs = DFS()
        for x in range(len(board)):
            for y in range(len(board[0])):
                is_visited = set()
                path = []
                dfs.traverse(
                    is_visited,
                    x,y,
                    board,
                    tries.root,
                    path,
                    False
                )
        #print(dfs.result)
        return list(dfs.result)