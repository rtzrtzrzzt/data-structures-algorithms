#字典树节点
class TrieNode:
    #构造函数
    def __init__(self) -> None:
        self.children = {}  # pyright: ignore[reportUnannotatedClassAttribute]
        self.end = 0  # pyright: ignore[reportUnannotatedClassAttribute]
        self.Pass = 0  # pyright: ignore[reportUnannotatedClassAttribute]

#字典树(前缀树)
class Trie:
    #构造函数
    def __init__(self) -> None:
        self.root = TrieNode()  # pyright: ignore[reportUnannotatedClassAttribute]
    #插入一个单词
    def insert(self,word:str) -> None:
        node = self.root
        node.Pass += 1
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.Pass += 1
        node.end += 1
    #查找一个单词是否存在
    def search(self,word:str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False    # pyright: ignore[reportReturnType]
            node = node.children[char]
        return node.end > 0   # pyright: ignore[reportReturnType, reportUnknownVariableType]
    #查找是否存在以某个前缀开头的单词
    def startsWith(self,prefix:str) -> int:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return 0
            node = node.children[char]
        return node.Pass

    #删除一个单词
    def delete(self,word:str) -> None:
        if not self.search(word):
            return
        node = self.root
        node.Pass -= 1
        for c in word:
            child = node.children[c]
            child.Pass -= 1
            if child.Pass == 0:
                del node.children[c]
                return
            node = child
        node.end -= 1