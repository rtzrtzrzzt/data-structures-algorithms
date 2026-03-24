#include <unordered_map>
#include <vector>
#include <unordered_set>
#include <queue>
#include <algorithm>
using namespace std;
class Node;
class Edge;

//边的定义
class Edge{
public:
    int weight;
    Node* from;
    Node* to;
    Edge(int weight,Node* from,Node* to){
        this->weight = weight;
        this->from = from;
        this->to = to;
    }
    
};

//点的定义
class Node{
public:
    int value;
    int inDegree;
    int outDegree;
    vector<Node*> nexts;
    vector<Edge*> edges;
    Node(int value){
        this->value = value;
        inDegree = 0;
        outDegree = 0;
    }
};

//图的定义
class Graph{
public:
    unordered_map<int,Node*> nodes;
    unordered_set<Edge*> edges;
};

//图的构建
class Create{
    //从边的信息构建图 [起点值，终点值，权重]
    Graph createGraph(vector<vector<int>>& matrix){
        Graph graph;
        for(auto& item:matrix){
            int fromVal = item[0];
            int toVal = item[1];
            int weight = item[2];
            if(graph.nodes.find(fromVal)==graph.nodes.end()){
                graph.nodes[fromVal] = new Node(fromVal);
            }
            if(graph.nodes.find(toVal)==graph.nodes.end()){
                graph.nodes[toVal] = new Node(toVal);
            }
            Node* fromNode = graph.nodes[fromVal];
            Node* toNode = graph.nodes[toVal];
            Edge* newEdge = new Edge(weight,fromNode,toNode);
            fromNode->nexts.push_back(toNode);
            fromNode->edges.push_back(newEdge);
            fromNode->outDegree++;
            toNode->inDegree++;
            graph.edges.insert(newEdge);
        }
        return graph;
    }
};

//图的遍历
class GraphTraversal{
private:
    //DFS辅助函数
    void dfsHelper(Node* node,unordered_set<Node*>& visited,vector<int>& res){
        visited.insert(node);
        res.push_back(node->value);
        for(Node* next:node->nexts){
            if(visited.find(next) == visited.end()){
                dfsHelper(next,visited,res);
            }
        }
    }

public:
    //深度优先遍历
    vector<int> DFS(Node* start){
        vector<int> res;
        unordered_set<Node*> visited;
        dfsHelper(start,visited,res);
        return res;
    }

    //广度优先遍历
    vector<int> BFS(Node* start){
        vector<int> res;
        queue<Node*> q;
        unordered_set<Node*> visited;
        q.push(start);
        visited.insert(start);
        while(!q.empty()){
            Node* node = q.front();
            res.push_back(node->value);
            q.pop();
            for(Node* next:node->nexts){
                if(visited.find(next) == visited.end()){
                    visited.insert(next);
                    q.push(next);
                }
            }
        }
        return res;
    }
};

//拓扑排序
class TopologicalSort{
public:
    //Kahn
    vector<int> Kahn(Graph& graph){
        unordered_map<Node*,int> inDegreeMap;
        for(auto& pair:graph.nodes){
            inDegreeMap[pair.second] = pair.second->inDegree;
        }
        queue<Node*> q;
        for(auto& pair:inDegreeMap){
            if(pair.second == 0){
                q.push(pair.first);
            }
        }
        vector<int> res;
        while(!q.empty()){
            Node* node = q.front();
            q.pop();
            res.push_back(node->value);
            for(Node* next:node->nexts){
                inDegreeMap[next]--;
                if(next->inDegree == 0){
                    q.push(next);
                }
            }
        }
        if(res.size() != graph.nodes.size()){
            return {};
        }
        return res;
    }
};

//并查集
class UnionFind{
    unordered_map<int,int> parent;
    unordered_map<int,int> rankMap;
public:
    //用图中的所有节点初始化并查集
    void init(unordered_map<int,Node*>& nodes){
        for(auto& pair:nodes){
            parent[pair.first] = pair.first;
            rankMap[pair.first] = 0;
        }
    }

    //查找x所在集合的根节点（带路径压缩）
    int find(int x){
        if(parent[x] != x){
            parent[x] = find(parent[x]);
        }
        return parent[x];
    }

    //合并x和y所在的集合
    bool unite(int x,int y){
        int rootX = find(x);
        int rootY = find(y);
        if(rootX == rootY){
            return false;
        }
        if(rankMap[rootX] < rankMap[rootY]){
            parent[rootX] = rootY;
        }else if(rankMap[rootX] > rankMap[rootY]){
            parent[rootY] = rootX;
        }else{
            parent[rootY] = rootX;
            rankMap[rootX]++;
        }
        return true;
    }

    //判断两个节点是否在同一集合中
    bool isConnected(int x,int y){
        return find(x) == find(y);
    }
};

//最小生成树
class MinSpanningTree{
public:
    //Kruskal
    int Kruskal(Graph& graph){
        vector<Edge*> sortedEdges(graph.edges.begin(),graph.edges.end());
        sort(sortedEdges.begin(),sortedEdges.end(),[](Edge* a,Edge* b){
            return a->weight < b->weight;
        });
        UnionFind uf;
        uf.init(graph.nodes);
        int totalWeight = 0;
        int edgeCount = 0;
        int nodeCount = graph.nodes.size();
        for(Edge* edge:sortedEdges){
            if(uf.unite(edge->from->value,edge->to->value)){
                totalWeight += edge->weight;
                edgeCount++;
                if(edgeCount == nodeCount - 1){
                    break;
                }
            }
        }
        return totalWeight;
    }

    //Prim
    int Prim(Graph& graph,Node* start){
        auto cmp = [](pair<int,Node*>& a,pair<int,Node*>& b){
            return a.first > b.first;
        };
        priority_queue<pair<int,Node*>,vector<pair<int,Node*>>,decltype(cmp)> minHeap(cmp);
        unordered_set<Node*> inMST;
        int totalWeight = 0;
        minHeap.push({0,start});
        while(!minHeap.empty() && (int)inMST.size() < (int)graph.nodes.size()){
            auto pair = minHeap.top();
            minHeap.pop();
            if(inMST.count(pair.second)) continue;
            inMST.insert(pair.second);
            totalWeight += pair.first;
            for(Edge* edge : pair.second->edges){
                Node* next = edge->to;
                if(!inMST.count(next)){
                    minHeap.push({edge->weight,next});
                }
            }
        }
        return totalWeight;
    }
};

//最短路径
class ShortestPath{
public:
    //Dijkstra
    unordered_map<int,int> Dijkstra(Node* start){
        auto cmp = [](pair<int,Node*>& a,pair<int,Node*>& b){
            return a.first > b.first;
        };
        priority_queue<pair<int,Node*>,vector<pair<int,Node*>>,decltype(cmp)> minHeap(cmp);
        unordered_map<int,int> dist;
        unordered_set<Node*> visited;
        dist[start->value] = 0;
        minHeap.push({0,start});
        while(!minHeap.empty()){
            auto pair = minHeap.top();
            minHeap.pop();
            if(visited.count(pair.second)){
                continue;
            }
            visited.insert(pair.second);
            for(Edge* edge:pair.second->edges){
                Node* next = edge->to;
                int newDist = pair.first + edge->weight;
                if(dist.find(next->value) == dist.end() || newDist < dist[next->value]){
                    dist[next->value] = newDist;
                    minHeap.push({newDist,next});
                }
            }
        }
        return dist;
    }
};