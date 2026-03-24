#include <queue>
#include <stack>
using namespace std;

//用队列实现栈
class MyStack{
private:
    queue<int> q1;
    queue<int> q2;
public:
    //构造函数
    MyStack(){
        q1 = queue<int>();
        q2 = queue<int>();
    }
    //入栈
    void push(int x){
        q2.push(x);
        while(!q1.empty()){
            q2.push(q1.front());
            q1.pop();
        }
        swap(q1,q2);
    }
    //出栈
    int pop(){
        int result = q1.front();
        q1.pop();
        return result;
    }
    //获取栈顶元素
    int top(){
        return q1.front();
    }
    //判断栈是否为空
    bool empty(){
        return q1.empty();
    }
};

//用栈实现队列
class MyQueue{
private:
    stack<int> st1;
    stack<int> st2;
public:
    //构造函数
    MyQueue(){
        st1 = stack<int>();
        st2 = stack<int>();
    }
    //入队
    void push(int x){
        while(!st1.empty()){
            st2.push(st1.top());
            st1.pop();
        }
        st2.push(x);
        while(!st2.empty()){
            st1.push(st2.top());
            st2.pop();
        }
    }
    //出队
    int pop(){
        int res = st1.top();
        st1.pop();
        return res;
    }
    //获取队首元素
    int peek(){
        return st1.top();
    }
    //判断队列是否为空
    bool empty(){
        return st1.empty();
    }
};