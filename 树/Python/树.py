from collections import deque
import heapq
from typing import Optional

#定义树节点
class TreeNode:
    def __init__(self,x:int) -> None:
        self.val:int = x
        self.left:TreeNode
        self.right:TreeNode

#深度优先遍历
class DFS:
    #前序遍历
    def preOrder(self,root:TreeNode) -> None:
        if not root:
            return  # pyright: ignore[reportUnreachable]
        print(root.val)
        self.preOrder(root.left)
        self.preOrder(root.right)

    #中序遍历
    def inOrder(self,root:TreeNode) -> None:
        if not root:
            return  # pyright: ignore[reportUnreachable]
        self.inOrder(root.left)
        print(root.val)
        self.inOrder(root.right)

    #后序遍历
    def postOrder(self,root:TreeNode) -> None:
        if not root:
            return  # pyright: ignore[reportUnreachable]
        self.postOrder(root.left)
        self.postOrder(root.right)

#广度优先遍历
class BFS:
    #层序遍历
    def levelOrder(self,root:TreeNode) -> None:
        if not root:
            return  # pyright: ignore[reportUnreachable]
        q:deque(TreeNode) = deque()  # pyright: ignore[reportInvalidTypeForm, reportArgumentType, reportUnknownVariableType]
        q.append(root)  # pyright: ignore[reportUnknownMemberType]
        while q:
            levelSize = len(q)  # pyright: ignore[reportUnknownArgumentType]
            for _ in range(levelSize):
                node= q.popleft()  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
                print(node.val)  # pyright: ignore[reportUnknownMemberType, reportUnknownArgumentType]
                if node.left:  # pyright: ignore[reportUnknownMemberType]
                    q.append(node.left)  # pyright: ignore[reportUnknownMemberType]
                if node.right:  # pyright: ignore[reportUnknownMemberType]
                    q.append(node.right)  # pyright: ignore[reportUnknownMemberType]

#树的操作
class TreeOperations:
    #判断两棵树是否镜像对称
    def __isMirror(self,p:TreeNode,q:TreeNode) -> bool:
        if not p and not q:
            return True  # pyright: ignore[reportUnreachable]
        if not p or not q:
            return False  # pyright: ignore[reportUnreachable]
        if p.val != q.val:
            return False
        return self.__isMirror(p.left,q.right) and self.__isMirror(p.right,q.left)

    #判断两棵树是否相同
    def isSameTree(self,p:TreeNode,q:TreeNode) -> bool:
        if not p and not q:
            return True  # pyright: ignore[reportUnreachable]
        if not p or not q:
            return False  # pyright: ignore[reportUnreachable]
        if p.val != q.val:
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)

    #判断一棵树是否对称
    def isSymmetric(self,root:TreeNode) -> bool:
        if not root:
            return True  # pyright: ignore[reportUnreachable]
        return self.__isMirror(root.left,root.right)

    #翻转一棵树
    def invertTree(self,root:TreeNode) -> Optional[TreeNode]:
        if not root:
            return None;  # pyright: ignore[reportUnreachable]
        left = self.invertTree(root.left)
        right = self.invertTree(root.right)
        root.left = right  # pyright: ignore[reportAttributeAccessIssue]
        root.right = left  # pyright: ignore[reportAttributeAccessIssue]
        return root

    #找到一棵树的最低公共祖先
    def lowestCommonAncestor(self,root:TreeNode,p:TreeNode,q:TreeNode) -> Optional[TreeNode]:
        if not root:
            return None;  # pyright: ignore[reportUnreachable]
        curr = root
        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            else:
                return curr
        return None;

#二叉搜索树的操作
class BSTOperations:
    #在二叉搜索树中搜索一个值
    def search(self,root:TreeNode,target:int) -> Optional[TreeNode]:
        if not root:
            return None;  # pyright: ignore[reportUnreachable]
        if root.val == target:
            return root
        if root.val > target:
            return self.search(root.left,target)
        else:
            return self.search(root.right,target)

    #在二叉搜索树中插入一个值
    def insert(self,root:TreeNode,val:int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val)  # pyright: ignore[reportUnreachable]
        if root.val > val:
            root.left = self.insert(root.left,val)  # pyright: ignore[reportAttributeAccessIssue]
        else:
            root.right = self.insert(root.right,val)  # pyright: ignore[reportAttributeAccessIssue]
        return root

    #在二叉搜索树中找到最小值
    def findMin(self,root:TreeNode) -> Optional[TreeNode]:
        if not root:
            return None;  # pyright: ignore[reportUnreachable]
        while root.left:
            root = root.left
        return root

    #在二叉搜索树中删除一个值
    def Delete(self,root:TreeNode,val:int) -> Optional[TreeNode]:
        if not root:
            return None;  # pyright: ignore[reportUnreachable]
        if root.val > val:
            root.left = self.Delete(root.left,val)  # pyright: ignore[reportAttributeAccessIssue]
        elif root.val < val:
            root.right = self.Delete(root.right,val)  # pyright: ignore[reportAttributeAccessIssue]
        else:
            if not root.left and not root.right:
                return None;
            elif not root.left:
                return root.right
            elif not root.right:
                return root.left
            else:
                minNode = self.findMin(root.right)
                root.val = minNode.val  # pyright: ignore[reportOptionalMemberAccess]
                root.right = self.Delete(root.right,minNode.val)  # pyright: ignore[reportAttributeAccessIssue, reportOptionalMemberAccess]
        return root

    #判断一棵树是否是二叉搜索树
    def isValidBST(self,root:TreeNode) -> bool:
        return self.__validate(root,float('-inf'),float('inf'))  # pyright: ignore[reportArgumentType]

    #判断一棵树是否是二叉搜索树的辅助函数
    def __validate(self,root:TreeNode,minVal:int,maxVal:int) -> bool:
        if not root:
            return True  # pyright: ignore[reportUnreachable]
        if root.val <= minVal or root.val >= maxVal:
            return False
        return self.__validate(root.left,minVal,root.val) and self.__validate(root.right,root.val,maxVal)

#构建树
class BuildTree:
    def __init__(self) -> None:
        self.inorderMap:dict[int,int] = {}
    
    #根据前序遍历和中序遍历构建一棵树的辅助函数
    def __buildPreIn(self,preOrder:list[int],preStart:int,preEnd:int,inOrder:list[int],inStart:int,inEnd:int) -> Optional[TreeNode]:
        if preStart > preEnd or inStart > inEnd:
            return None
        rootVal = preOrder[preStart]
        root = TreeNode(rootVal)
        inorderIndex = self.inorderMap[rootVal]
        leftTreeSize = inorderIndex - inStart
        root.left = self.__buildPreIn(preOrder,preStart + 1,preStart + leftTreeSize,inOrder,inStart,inorderIndex - 1)  # pyright: ignore[reportAttributeAccessIssue]
        root.right = self.__buildPreIn(preOrder,preStart + leftTreeSize + 1,preEnd,inOrder,inorderIndex + 1,inEnd)    # pyright: ignore[reportAttributeAccessIssue]
        return root

    #根据后序遍历和中序遍历构建一棵树的辅助函数
    def __buildPostIn(self,postOrder:list[int],postStart:int,postEnd:int,inOrder:list[int],inStart:int,inEnd:int) -> Optional[TreeNode]:
        if postStart > postEnd or inStart > inEnd:
            return None
        rootVal = postOrder[postEnd]
        root = TreeNode(rootVal)
        inorderIndex = self.inorderMap[rootVal]
        leftTreeSize = inorderIndex - inStart
        root.left = self.__buildPostIn(postOrder,postStart,postStart + leftTreeSize - 1,inOrder,inStart,inorderIndex - 1)  # pyright: ignore[reportAttributeAccessIssue]
        root.right = self.__buildPostIn(postOrder,postStart + leftTreeSize,postEnd - 1,inOrder,inorderIndex + 1,inEnd)  # pyright: ignore[reportAttributeAccessIssue]
        return root

    #根据前序遍历和中序遍历构建一棵树
    def buildFromPreIn(self,preOrder:list[int],inOrder:list[int]) -> Optional[TreeNode]:
        for i in range(len(inOrder)):
            self.inorderMap[inOrder[i]] = i
        return self.__buildPreIn(preOrder,0,len(preOrder) - 1,inOrder,0,len(inOrder) - 1)

    #根据后序遍历和中序遍历构建一棵树
    def buildFromPostIn(self,postOrder:list[int],inOrder:list[int]) -> Optional[TreeNode]:
        for i in range(len(inOrder)):
            self.inorderMap[inOrder[i]] = i
        return self.__buildPostIn(postOrder,0,len(postOrder) - 1,inOrder,0,len(inOrder) - 1)

#哈夫曼树节点
class HuffmanNode:
    def __init__(self,ch:str,freq:int) -> None:
        self.ch:str = ch
        self.freq:int = freq
        self.left:Optional[HuffmanNode] = None
        self.right:Optional[HuffmanNode] = None

    def __lt__(self,other:"HuffmanNode") -> bool:
        return self.freq < other.freq

#哈夫曼树
class HuffmanTree:
    def __init__(self) -> None:
        self.root:Optional[HuffmanNode] = None
        self.HuffmanCode:dict[str,str] = {}

    #生成哈夫曼编码的辅助函数
    def __generateCodes(self,node:Optional[HuffmanNode],code:str) -> None:
        if not node:
            return
        if node.left == None and node.right == None:
            self.HuffmanCode[node.ch] = code
            return
        self.__generateCodes(node.left,code + "0")
        self.__generateCodes(node.right,code + "1")

    #生成哈夫曼树
    def buildHuffmanTree(self,freqMap:dict[str,int]) -> None:
        minHeap:list[HuffmanNode] = []
        for ch,freq in freqMap.items():
            heapq.heappush(minHeap,HuffmanNode(ch,freq))
        while len(minHeap) > 1:
            left = heapq.heappop(minHeap)
            right = heapq.heappop(minHeap)
            parent = HuffmanNode('\0',left.freq + right.freq)
            parent.left = left
            parent.right = right
            heapq.heappush(minHeap,parent)
        self.root = minHeap[0]
        self.__generateCodes(self.root,"")

    #获取哈夫曼编码表
    def getCodeTable(self) -> dict[str,str]:
        return self.HuffmanCode

    #将字符串转换为哈夫曼编码
    def encode(self,text:str) -> str:
        encoded = ""
        for c in text:
            encoded += self.HuffmanCode[c]
        return encoded

    #将哈夫曼编码转换回字符串
    def decode(self,encoded:str) -> str:
        decoded = ""
        cur = self.root
        for bit in encoded:
            if bit == '0':
                cur = cur.left  # pyright: ignore[reportOptionalMemberAccess]
            else:
                cur = cur.right  # pyright: ignore[reportOptionalMemberAccess]
            if not cur.left and not cur.right:  # pyright: ignore[reportOptionalMemberAccess]
                decoded += cur.ch  # pyright: ignore[reportOptionalMemberAccess]
                cur = self.root
        return decoded

    #计算WPL(带权路径长度)
    def calculateWPL(self,freqMap:dict[str,int]) -> int:
        wpl = 0
        for ch,code in self.HuffmanCode.items():
            codeLen = len(code)
            freq = freqMap[ch]
            wpl += freq * codeLen
        return wpl