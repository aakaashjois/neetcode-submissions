class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.is_end = True
            curr.word = word

        rows = len(board)
        cols = len(board[0])
        results = []

        def dfs(r, c, node):
            nonlocal results

            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            char = board[r][c]
            if char == "#" or char not in node.children:
                return

            next_node = node.children[char]
            if next_node.is_end:
                results.append(next_node.word)
                next_node.is_end = False

            board[r][c] = "#"
            dfs(r + 1, c, next_node)
            dfs(r - 1, c, next_node)
            dfs(r, c + 1, next_node)
            dfs(r, c - 1, next_node)
            board[r][c] = char

        for row in range(rows):
            for col in range(cols):
                dfs(row, col, root)
        
        return results