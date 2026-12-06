class WordDictionary:

    def __init__(self):
        self.root = dict()
        self.stop = "STOP"

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr:
                curr[c] = dict()
            curr = curr[c]
        curr[self.stop] = True

    def search(self, word: str) -> bool:

        def dfs(node, i):
            if i == len(word):
                return self.stop in node
            
            c = word[i]
            if c == ".":
                for key, child in node.items():
                    if key != self.stop and dfs(child, i + 1):
                        return True
                return False

            if c in node:
                return dfs(node[c], i + 1)
            return False
        
        return dfs(self.root, 0)
