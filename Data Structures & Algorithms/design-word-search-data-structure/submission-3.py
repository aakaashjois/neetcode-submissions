class WordDictionary:

    def __init__(self):
        self.root = dict()
        self.stop = "#"

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr:
                curr[c] = dict()
            curr = curr[c]
        curr[self.stop] = True

    def search(self, word: str) -> bool:
        stack = [(self.root, 0)]
        while stack:
            node, i = stack.pop()
            if i == len(word):
                return self.stop in node
            c = word[i]
            if c == ".":
                for key, child in node.items():
                    if key != self.stop:
                        stack.append((child, i + 1))
            else:
                if c in node:
                    stack.append((node[c], i + 1))
        return False
