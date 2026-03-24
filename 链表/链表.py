from typing import Optional

#定义链表节点
class ListNode:
    def __init__(self,val:int,next:Optional["ListNode"]) -> None:
        self.val:int = val
        self.next:Optional["ListNode"] = next

#链表的操作
class Operations:
    #在链表中插入一个值
    def insert(self,head:Optional[ListNode],pos:int,value:int) -> Optional[ListNode]:
        curr = head
        temp = ListNode(value,None)
        for _ in range(pos):
            curr = curr.next  # pyright: ignore[reportOptionalMemberAccess]
        temp.next = curr.next  # pyright: ignore[reportOptionalMemberAccess]
        curr.next = temp  # pyright: ignore[reportOptionalMemberAccess]
        return head

    #在链表中删除一个值
    def Delete(self,head:Optional[ListNode],pos:int) -> Optional[ListNode]:
        curr = head
        for _ in range(pos-1):
            curr = curr.next  # pyright: ignore[reportOptionalMemberAccess]
        temp = curr.next  # pyright: ignore[reportOptionalMemberAccess]
        curr.next = temp.next  # pyright: ignore[reportOptionalMemberAccess]
        temp.next = None # pyright: ignore[reportOptionalMemberAccess]
        del temp

    #在链表中找到一个值的索引
    def findWithValue(self,head:Optional[ListNode],value:int) -> int:
        curr = head
        index = 0
        while curr is not None:
            if curr.val == value:
                return index
            curr = curr.next
            index += 1
        return -1
    
    #计算链表的长度
    def length(self,head:Optional[ListNode]) -> int:
        curr = head
        len = 0
        while curr is not None:
            curr = curr.next
            len += 1
        return len
    
    #在链表中找到一个索引的节点
    def findWithIndex(self,head:Optional[ListNode],index:int) -> Optional[ListNode]:
        curr = head
        for _ in range(index):
            curr = curr.next  # pyright: ignore[reportOptionalMemberAccess]
        return curr
    
    #反转链表的一部分
    def reverseBetween(self,head:Optional[ListNode],left:int,right:int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        prev = dummy
        for _ in range(1,left):
            prev = prev.next  # pyright: ignore[reportOptionalMemberAccess]
        curr = prev.next  # pyright: ignore[reportOptionalMemberAccess]
        for _ in range(left,right):
            temp_next = curr.next  # pyright: ignore[reportOptionalMemberAccess]
            curr.next = temp_next.next  # pyright: ignore[reportOptionalMemberAccess]
            temp_next.next = prev.next  # pyright: ignore[reportOptionalMemberAccess]
            prev.next = temp_next  # pyright: ignore[reportOptionalMemberAccess]
        return dummy.next

#循环链表的问题
class CirculProblem:
    #判断链表是否有环
    def hasCycle(self,head:Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next  # pyright: ignore[reportOptionalMemberAccess]
            fast = fast.next.next
            if slow == fast:
                return True
        return False
    
    #找到链表的环的入口
    def detectCycle(self,head:Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next  # pyright: ignore[reportOptionalMemberAccess]
            fast = fast.next.next
            if slow == fast:
                fast = head
                while fast != slow:
                    fast = fast.next  # pyright: ignore[reportOptionalMemberAccess]
                    slow = slow.next  # pyright: ignore[reportOptionalMemberAccess]
                return fast
        return None