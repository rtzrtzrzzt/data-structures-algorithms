#include <iostream>
#include <string>
#include <unordered_map>
using namespace std;
//树的节点类
class TreeNode{
public:
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x){
        val = x;
        left = nullptr;
        right = nullptr;
    }
};

//深度优先遍历
class DFS{
public:
    //前序遍历
    void preOrder(TreeNode* root){
        if(root == nullptr){
            return;
        }
        cout << root->val << endl;
        preOrder(root->left);
        preOrder(root->right);
    }
    //中序遍历
    void inOrder(TreeNode* root){
        if(root == nullptr){
            return;
        }
        inOrder(root->left);
        cout << root->val << endl;
        inOrder(root->right);
    }
    //后序遍历
    void postOrder(TreeNode* root){
        if(root == nullptr){
            return;
        }
        postOrder(root->left);
        postOrder(root->right);
        cout << root->val << endl;
    }
};

//广度优先遍历
class BFS{
public:
    //层序遍历
    void levelOrder(TreeNode* root){
        if(root == nullptr){
            return;
        }
        queue<TreeNode*> q;
        q.push(root);
        while(!q.empty()){
            int levelSize = q.size();
            for(int i = 0;i<levelSize;i++){
                TreeNode* node = q.front();
                q.pop();
                cout << node->val << endl;
                if(node->left != nullptr){
                    q.push(node->left);
                }
                if(node->right != nullptr){
                    q.push(node->right);
                }
            }
        }
    }
};

//树的操作
class TreeOperations{
private:
    //判断两棵树是否镜像对称
    bool isMirror(TreeNode* p,TreeNode* q){
        if(p == nullptr && q == nullptr){
            return true;
        }
        if(p == nullptr || q == nullptr){
            return false;
        }
        if(q->val != p->val){
            return false;
        }
        return isMirror(p->left,q->right) && isMirror(p->right,q->left);
    }
public:
    //判断两棵树是否相同
    bool isSameTree(TreeNode* p,TreeNode* q){
        if(p == nullptr && q == nullptr){
            return true;
        }
        if(p == nullptr || q == nullptr){
            return false;
        }
        if(p->val != q->val){
            return false;
        }
        return isSameTree(p->left,q->left) && isSameTree(p->right,q->right);
    }

    //判断一棵树是否对称
    bool isSymmetric(TreeNode* root){
        if(root == nullptr){
            return true;
        }
        return isMirror(root->left,root->right);
    }

    //翻转一棵树
    TreeNode* invertTree(TreeNode* root){
        if(root == nullptr){
            return nullptr;
        }
        TreeNode* left = invertTree(root->left);
        TreeNode* right = invertTree(root->right);
        root->right = left;
        root->left = right;
        return root;
    }

    //找到一棵树的最低公共祖先
    TreeNode* lowestCommonAncestor(TreeNode* root,TreeNode* p,TreeNode* q){
        if(root == nullptr){
            return nullptr;
        }
        TreeNode* curr = root;
        while(curr){
            if(p->val < curr->val && q->val < curr->val){
                curr = curr->left;
            }else if(p->val > curr->val && q->val > curr->val){
                curr = curr->right;
            }else{
                return curr;
            }
        }
        return nullptr;
    }
};

//二叉搜索树的操作
class BSTOperations{
public:
    //在二叉搜索树中搜索一个值
    TreeNode* search(TreeNode* root,int target){
        if(root == nullptr){
            return nullptr;
        }
        if(root->val == target){
            return root;
        }
        if(root->val > target){
            return search(root->left,target);
        }else{
            return search(root->right,target);
        }
    }

    //在二叉搜索树中插入一个值
    TreeNode* insert(TreeNode* root,int val){
        if(root == nullptr){
            return new TreeNode(val);
        }
        if(root->val > val){
            root->left = insert(root->left,val);
        }else{
            root->right = insert(root->right,val);
        }
        return root;
    }

    //在二叉搜索树中找到最小值
    TreeNode* findMin(TreeNode* root){
        if(root == nullptr){
            return nullptr;
        }
        while(root->left != nullptr){
            root = root->left;
        }
        return root;
    }

    //在二叉搜索树中删除一个值
    TreeNode* Delete(TreeNode* root,int val){
        if(root == nullptr){
            return nullptr;
        }
        if(root->val > val){
            return Delete(root->left,val);
        }else if(root->val < val){
            return Delete(root->right,val);
        }else{
            if(root->left == nullptr && root->right == nullptr){
                return nullptr;
            }else if(root->left == nullptr){
                return root->right;
            }else if(root->right == nullptr){
                return root->left;
            }else{
                TreeNode* minNode = findMin(root->right);
                root->val = minNode->val;
                root->right = Delete(root->right,minNode->val);
            }
        }
        return root;
    }

    //判断一棵树是否是二叉搜索树
    bool isValidBST(TreeNode* root){
        return validate(root,LONG_MIN,LONG_MAX);
    }

    //判断一棵树是否是二叉搜索树的辅助函数
    bool validate(TreeNode* root,long long minVal,long long maxVal){
        if(root == nullptr){
            return true;
        }
        if(root->val <= minVal || root->val >= maxVal){
            return false;
        }
        return validate(root->left,minVal,root->val) 
        && validate(root->right,root->val,maxVal);
    }
};

//构建树
class BuildTree{
private:
    unordered_map<int,int> inorderMap;

    //根据前序遍历和中序遍历构建一棵树的辅助函数
    TreeNode* buildPreIn(vector<int>& preOrder,int preStart,int preEnd,
                        vector<int>& inOrder,int inStart,int inEnd){
        if(preStart > preEnd || inStart > inEnd){
            return nullptr;
        }
        int rootVal = preOrder[preStart];
        TreeNode* root = new TreeNode(rootVal);
        int inorderIndex = inorderMap[rootVal];
        int leftTreeSize = inorderIndex - inStart;
        root->left = buildPreIn(preOrder,preStart + 1,preStart + leftTreeSize,inOrder,inStart,inorderIndex-1);
        root->right = buildPreIn(preOrder,preStart + leftTreeSize + 1,preEnd,inOrder,inorderIndex + 1,inEnd);
        return root;
    }

    //根据后序遍历和中序遍历构建一棵树的辅助函数
    TreeNode* buildPostIn(vector<int>& postOrder,int postStart,int postEnd,
                        vector<int>& inOrder,int inStart,int inEnd){
        if(postStart > postEnd || inStart > inEnd){
            return nullptr;
        }
        int rootVal = postOrder[postEnd];
        TreeNode* root = new TreeNode(rootVal);
        int inorderIndex = inorderMap[rootVal];
        int leftTreeSize = inorderIndex - inStart;
        root->left = buildPostIn(postOrder,postStart,postStart + leftTreeSize - 1,inOrder,inStart,inorderIndex - 1);
        root->right = buildPostIn(postOrder,postStart + leftTreeSize,postEnd - 1,inOrder,inorderIndex + 1,inEnd);
        return root;
    }
public:
    //根据前序遍历和中序遍历构建一棵树
    TreeNode* buileFromPreIn(vector<int>& preOrder,vector<int>& inOrder){
        for(int i = 0;i < inOrder.size();i++){
            inorderMap[inOrder[i]] = i;
        }
        return buildPreIn(preOrder,0,preOrder.size() - 1,inOrder,0,inOrder.size() - 1);
    }

    //根据后序遍历和中序遍历构建一棵树
    TreeNode* buileFromPostIn(vector<int>& postOrder,vector<int>& inOrder){
        for(int i = 0;i < inOrder.size();i++){
            inorderMap[inOrder[i]] = i;
        }
        return buildPostIn(postOrder,0,postOrder.size() - 1,inOrder,0,inOrder.size() - 1);
    }
};

//哈夫曼树节点
class HuffmanNode{
public:
    char ch;
    int freq;
    HuffmanNode* left;
    HuffmanNode* right;
    HuffmanNode(char ch,int freq){
        this->ch = ch;
        this->freq = freq;
        this->left = nullptr;
        this->right = nullptr;
    }
};

//比较器
class Compare{
public:
    bool operator()(HuffmanNode* a,HuffmanNode* b){
        return a->freq > b->freq;
    }
};

//哈夫曼树
class HuffmanTree{
private:
    HuffmanNode* root;
    unordered_map<char,string> HuffmanCode;

    //生成哈夫曼编码的辅助函数
    void generateCodes(HuffmanNode* node,string code){
        if(node == nullptr){
            return;
        }
        if(node->left == nullptr && node->right == nullptr){
            HuffmanCode[node->ch] = code;
            return;
        }
        generateCodes(node->left,code + "0");
        generateCodes(node->right,code + "1");
    }

    //释放哈夫曼树的辅助函数
    void destroy(HuffmanNode* node){
        if(node == nullptr){
            return;
        }
        destroy(node->left);
        destroy(node->right);
        delete node;
    }
public:
    //构造函数
    HuffmanTree(){
        root = nullptr;
    }
    //析构函数
    ~HuffmanTree(){
        destroy(root);
    }
    //生成哈夫曼树
    void buildHuffmanTree(unordered_map<char,int>& freqMap){
        priority_queue<HuffmanNode*,vector<HuffmanNode*>,Compare> minHeap;
        for(auto& pair:freqMap){
            minHeap.push(new HuffmanNode(pair.first,pair.second));
        }
        while(minHeap.size() > 1){
            HuffmanNode* left = minHeap.top();
            minHeap.pop();
            HuffmanNode* right = minHeap.top();
            minHeap.pop();
            HuffmanNode* parent = new HuffmanNode('\0',left->freq + right->freq);
            parent->left = left;
            parent->right = right;
            minHeap.push(parent);
        }
        root = minHeap.top();
        generateCodes(root,"");
    }

    //获取哈夫曼编码表
    unordered_map<char,string>& getCodeTable(){
        return HuffmanCode;
    }

    //将字符串转换为哈夫曼编码
    string encode(string& text){
        string encoded = "";
        for(char c:text){
            encoded += HuffmanCode[c];
        }
        return encoded;
    }

    //将哈夫曼编码转换回字符串
    string decode(string& encoded){
        string decoded = "";
        HuffmanNode* cur = root;
        for(char bit:encoded){
            if(bit == '0'){
                cur = cur->left;
            }else{
                cur = cur->right;
            }
            if(cur->left == nullptr && cur->right == nullptr){
                decoded += cur->ch;
                cur = root;
            }
        }
        return decoded;
    }

    //计算WPL(带权路径长度)
    int calculateWPL(unordered_map<char,int>& freqMap){
        int wpl = 0;
        for(auto& pair:HuffmanCode){
            char ch = pair.first;
            int codeLen = pair.second.length();
            int freq = freqMap[ch];
            wpl += freq * codeLen;
        }
        return wpl;
    }
};