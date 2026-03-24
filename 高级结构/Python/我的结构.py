from collections import deque

#用队列实现栈
class MyStack:
    def __init__(self) -> None:
        self.q1:deque[int] = deque()
        self.q2:deque[int] = deque()
    #入栈
    def push(self,x:int) -> None:
        self.q2.append(x)
        while not self.q1:
            self.q2.append(self.q1.popleft())
        self.q1,self.q2 = self.q2,self.q1
    #出栈
    def pop(self) -> int:
        return self.q1.popleft()
    #获取栈顶元素
    def top(self) -> int:
        return self.q1[0]
    #判断栈是否为空
    def empty(self) -> bool:
        return not self.q1

#用栈实现队列
class MyQueue:
    def __init__(self) -> None:
        self.st1:deque[int] = deque()
        self.st2:deque[int] = deque()
    #入队
    def push(self,x:int) -> None:
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st2.append(x)
        while self.st2:
            self.st1.append(self.st2.pop())
    #出队
    def pop(self) -> int:
        return self.st1.pop()
    #获取队首元素
    def peek(self) -> int:
        return self.st1[-1]
    #判断队列是否为空
    def empty(self) -> bool:
        return len(self.st1)==0