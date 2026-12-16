class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    # addWord method just as insert method in lc-208
    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end = True

    # DFS backtracking
    def search(self, word: str) -> bool:
        n = len(word)
        def dfs(node, idx) -> bool:
            if idx >= n:
                return node.is_end  # just a prefix match or word really exists?
            elif word[idx] == ".":  # wildcard search, search current node's children until there is a match or not at all
                for curr in node.children.values():
                    if dfs(curr, idx + 1):  # search recursively
                        return True
                return False
            elif word[idx] not in node.children:
                return False
            return dfs(node.children[word[idx]], idx + 1)  # word[idx] in children
        return dfs(self.root, 0)
    
# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)