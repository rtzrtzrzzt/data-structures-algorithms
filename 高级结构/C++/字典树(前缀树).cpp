#include <string>
#include <unordered_map>
using namespace std;

//字典树节点
class TrieNode{
public:
    unordered_map<char,TrieNode*> children;
    int pass;
    int end;

    //构造函数
    TrieNode(){
        pass = 0;
        end = 0;
    }

    //析构函数
    ~TrieNode(){
        for(auto& pair : children){
            delete pair.second;
        }
    }
};

//字典树(前缀树)
class Trie{
private:
    TrieNode* root;
public:
    //构造函数
    Trie(){
        root = new TrieNode();
    }

    //插入一个单词
    void insert(string word){
        if(word.empty()){
            return;
        }
        TrieNode* node = root;
        node->pass++;
        for(char c:word){
            if(node->children.find(c)==node->children.end()){
                node->children[c] = new TrieNode();
            }
            node = node->children[c];
            node->pass++;
        }
        node->end++;
    }

    //查找一个单词是否存在
    bool search(string word){
        if(word.empty()){
            return false;
        }
        TrieNode* node = root;
        for(char c:word){
            if(node->children.find(c)==node->children.end()){
                return false;
            }
            node = node->children[c];
        }
        return node->end > 0;
    }

    //查找是否存在以某个前缀开头的单词
    int startsWith(string prefix){
        if(prefix.empty()){
            return root->pass;
        }
        TrieNode* node = root;
        for(char c:prefix){
            if(node->children.find(c)==node->children.end()){
                return 0;
            }
            node = node->children[c];
        }
        return node->pass;
    }

    //删除一个单词
    void deleteWord(string word){
        if(word.empty() || !search(word)){
            return;
        }
        TrieNode* node = root;
        node->pass--;
        for(char c:word){
            TrieNode* child = node->children[c];
            child->pass--;
            if(child->pass == 0){
                delete child;
                node->children.erase(c);
                return;
            }
            node = child;
        }
        node->end--;
    }

    //析构函数
    ~Trie(){
        delete root;
    }
};