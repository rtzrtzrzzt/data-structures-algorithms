from __future__ import annotations
from collections import deque
import heapq

#边的定义
class Edge:
    def __init__(self,weight:int,from_node:"Node",to_node:"Node") -> None:
        self.weight:int = weight
        self.from_node:Node = from_node
        self.to_node:Node = to_node

#点的定义
class Node:
    def __init__(self,value:int) -> None:
        self.value:int = value
        self.inDegree:int = 0
        self.outDegree:int = 0
        self.nexts:list[Node] = []
        self.edges:list[Edge] = []

#图的定义
class Graph:
    def __init__(self) -> None:
        self.nodes:dict[int,Node] = {}
        self.edges:set[Edge] = set()

#图的构建
class Create:
    #从边的信息构建图 [起点值，终点值，权重]
    def createGraph(self,matrix:list[list[int]]) -> Graph:
        graph = Graph()
        for item in matrix:
            fromVal:int = item[0]
            toVal:int = item[1]
            weight:int = item[2]
            if fromVal not in graph.nodes:
                graph.nodes[fromVal] = Node(fromVal)
            if toVal not in graph.nodes:
                graph.nodes[toVal] = Node(toVal)
            fromNode:Node = graph.nodes[fromVal]
            toNode:Node = graph.nodes[toVal]
            newEdge:Edge = Edge(weight,fromNode,toNode)
            fromNode.nexts.append(toNode)
            fromNode.edges.append(newEdge)
            fromNode.outDegree+=1
            toNode.inDegree+=1
            graph.edges.add(newEdge)
        return graph

#图的遍历
class GraphTraversal:
    #DFS辅助函数
    def __dfsHelper(self,node:Node,visited:list[Node],res:list[int]) -> None:
        visited.append(node)
        res.append(node.value)
        for next in node.nexts:
            if next not in visited:
                self.__dfsHelper(next,visited,res)
    
    #深度优先遍历
    def DFS(self,start:Node) -> list[int]:
        res:list[int] = list()
        visited:list[Node] = list()
        self.__dfsHelper(start,visited,res)
        return res

    #广度优先遍历
    def BFS(self,start:Node) -> list[int]:
        res:list[int] = list()
        visited:list[Node] = list()
        q:deque[Node] = deque()
        q.append(start)
        visited.append(start)
        while q:
            node:Node = q[0]
            res.append(node.value)
            _ = q.popleft()
            for next in node.nexts:
                if next not in visited:
                    visited.append(next)
                    q.append(next)
        return res

#拓扑排序
class TopologicalSort:
    #Kahn
    def Kahn(self,graph:Graph) -> list[int]:
        inDegreeMap:dict[Node,int] = dict()
        for _,node in graph.nodes.items():
            inDegreeMap[node] = node.inDegree
        q:deque[Node] = deque()
        for node,in_deg in inDegreeMap.items():
            if in_deg == 0:
                q.append(node)
        res:list[int] = list()
        while q:
            node = q.popleft()
            res.append(node.value)
            for next in node.nexts:
                inDegreeMap[next] -= 1
                if next.inDegree == 0:
                    q.append(next)
        if len(res) != len(graph.nodes):
            return []
        return res

#并查集
class Unionfind:
    def __init__(self) -> None:
        self.parent:dict[int,int] = dict()
        self.rankMap:dict[int,int] = dict()

    #用图中的所有节点初始化并查集
    def init(self,nodes:dict[int,Node]) -> None:
        for val,_ in nodes.items():
            self.parent[val] = val
            self.rankMap[val] = 0

    #查找x所在集合的根节点（带路径压缩）
    def find(self,x:int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    #合并x和y所在的集合
    def unite(self,x:int,y:int) -> bool:
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX == rootY:
            return False
        if self.rankMap[rootX] < self.rankMap[rootY]:
            self.parent[rootX] = rootY
        elif self.rankMap[rootX] > self.rankMap[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rankMap[rootX]+=1
        return True

    #判断两个节点是否在同一集合中
    def isConnected(self,x:int,y:int) -> bool:
        return self.find(x) == self.find(y)

#最小生成树
class MinSpanningTree:
    #Kruskal
    def Kruskal(self,graph:Graph) -> int:
        sortedEdges = list(graph.edges)
        sortedEdges.sort(key = lambda egde:edge.weight)
        uf = Unionfind()
        uf.init(graph.nodes)
        totalWeight = 0
        edgeCount = 0
        nodeCount = len(graph.nodes)
        for edge in sortedEdges:
            if uf.unite(edge.from_node.value,edge.to_node.value):
                totalWeight += edge.weight
                edgeCount+=1
                if edgeCount == nodeCount - 1:
                    break
        return totalWeight

    #Prim
    def Prim(self, graph: Graph, start: Node) -> int:
        minHeap: list[tuple[int, int, Node]] = []
        inMST: set[Node] = set()
        totalWeight: int = 0
        heapq.heappush(minHeap, (0, start.value, start))
        while minHeap and len(inMST) < len(graph.nodes):
            pair: tuple[int, int, Node] = heapq.heappop(minHeap)
            if pair[2] in inMST:
                continue
            inMST.add(pair[2])
            totalWeight += pair[0]
            for edge in pair[2].edges:
                next_node: Node = edge.to_node
                if next_node not in inMST:
                    heapq.heappush(minHeap, (edge.weight, next_node.value, next_node))
        return totalWeight

#最短路径
class ShortestPath:
    #Dijkstra
    def Dijkstra(self, start: Node) -> dict[int, int]:
        minHeap: list[tuple[int, int, Node]] = []
        dist: dict[int, int] = dict()
        visited: set[Node] = set()
        dist[start.value] = 0
        heapq.heappush(minHeap, (0, start.value, start))
        while minHeap:
            pair: tuple[int, int, Node] = heapq.heappop(minHeap)
            if pair[2] in visited:
                continue
            visited.add(pair[2])
            for edge in pair[2].edges:
                next: Node = edge.to_node
                newDist: int = pair[0] + edge.weight
                if next.value not in dist or newDist < dist[next.value]:
                    dist[next.value] = newDist
                    heapq.heappush(minHeap, (newDist, next.value, next))
        return dist