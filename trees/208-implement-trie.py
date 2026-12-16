# create a TrieNode class, which holds edge values to its children. it does not contain data itself.
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False  # marking the end of a word inserted
    
class Trie:

    def __init__(self):
        self.root = TrieNode()

    # method insert
    # time complexity: O(L)
    # space complexity: O(L), at most L new nodes created
    # L: length of word
    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end = True

    # method search
    # time complexity: O(L)
    # space complexity: O(1)
    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end  # need to check if is_end to see word actually inserted, not a prefix of another word!

    # method startsWith
    # time complexity: O(L)
    # space complexity: O(1)
    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True  # no need to check if is_end here, either way the prefix is contained by the Trie
        
# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)