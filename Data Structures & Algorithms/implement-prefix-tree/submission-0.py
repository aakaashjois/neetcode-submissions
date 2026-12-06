class PrefixTree:

    def __init__(self):
        self.stop = "STOP"
        self.root = {}
        

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr:
                curr[c] = {}
            curr = curr[c]
        curr[self.stop] = True

    def walk(self, s: str):
        curr = self.root
        for c in s:
            if c not in curr:
                return None
            curr = curr[c]
        return curr

    def search(self, word: str) -> bool:
        node = self.walk(word)
        return bool(node and self.stop in node)

    def startsWith(self, prefix: str) -> bool:
        return self.walk(prefix) is not None
