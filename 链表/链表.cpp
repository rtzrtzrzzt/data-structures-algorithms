//定义链表节点
struct ListNode{
    int val;
    ListNode* next;
    ListNode(int x):val(x),next(nullptr){}
    ListNode(int x,ListNode* next):val(x),next(next){}
};

//链表的操作
class Operations{
    //在链表中插入一个值
    void insert(ListNode* head,int pos,int value){
        ListNode* curr = head;
        ListNode* temp = new ListNode(value);
        for(int i = 0;i<pos;i++){
            curr = curr->next;
        }
        temp->next = curr->next;
        curr->next = temp;
    }

    //在链表中删除一个值
    void Delete(ListNode* head,int pos){
        ListNode* curr = head;
        for(int i = 0;i<pos-1;i++){
            curr = curr->next;
        }
        ListNode* temp = curr->next;
        curr->next = temp->next;
        temp->next = nullptr;
        delete temp;
    }

    //在链表中找到一个值的索引
    int findWithValue(ListNode* head,int value){
        ListNode* curr = head;
        int index = 0;
        while(curr!=nullptr){
            if(curr->val==value){
                return index;
            }
            curr = curr->next;
            index++;
        }
        return -1;
    }

    //在链表中找到一个索引的节点
    ListNode* findWithIndex(ListNode* head,int index){
        ListNode* curr = head;
        for(int i = 0;i<index;i++){
            curr = curr->next;
        }
        return curr;
    }

    //计算链表的长度
    int length(ListNode* head){
        ListNode* curr = head;
        int len = 0;
        while(curr!=nullptr){
            curr = curr->next;
            len++;
        }
        return len;
    }

    //反转链表的一部分
    ListNode* reverseBetween(ListNode* head,int left,int right){
        ListNode* dummy = new ListNode(0,head);
        ListNode* prev = dummy;
        for(int i = 1;i<left;i++){
            prev = prev->next;
        }
        ListNode* curr = prev->next;
        for(int i = left;i<right;i++){
            ListNode* temp_next = curr->next;
            curr->next = temp_next->next;
            temp_next->next = prev->next;
            prev->next = temp_next;
        }
        return dummy->next;
    }
};

//循环链表的问题
class CirculProblem{
    //判断链表是否有环
    bool hasCycle(ListNode* head){
        ListNode* slow = head;
        ListNode* fast = head;
        while(fast != nullptr && fast->next != nullptr){
            slow = slow->next;
            fast = fast->next->next;
            if(slow==fast){
                return true;
            }
        }
        return false;
    }

    //找到链表的环的入口
    ListNode* detectCycle(ListNode* head){
        ListNode* slow = head;
        ListNode* fast = head;
        while(fast != nullptr && fast->next != nullptr){
            slow = slow->next;
            fast = fast->next->next;
            if(slow==fast){
                fast = head;
                while(fast != slow){
                    fast = fast->next;
                    slow = slow->next;
                }
                return fast;
            }
        }
        return nullptr;
    }
};