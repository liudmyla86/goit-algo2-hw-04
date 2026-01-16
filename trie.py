"""
Trie base class (Prefix tree)
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str, value) -> None:
        """ Adds a word to the tree with an associated meaning """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end_of_word = True
        node.value = value

    def get(self, key: str):
        """ Returns the value associated with a word """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        node = self.root
        for char in key:
            if char not in node.children:
                return None
            node = node.children[char]

        return node.value if node.is_end_of_word else None
    
    def contains(self, key: str) -> bool:
        """ Checks if a word exists in the tree """
        return self.get(key) is not None
    
    def _collect_all_words(self, node: TrieNode, prefix: str, words: list) -> None:
        """ Helper method for collecting all words from the current node """
        if node.is_end_of_word:
            words.append(prefix)

        for char, child_node in node.children.items():
            self._collect_all_words(child_node, prefix + char, words)

    def get_all_words(self) -> list:
        """ Returns all words in the tree """
        words = []
        self._collect_all_words(self.root, "", words)
        return words