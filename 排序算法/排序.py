#排序算法
class Sort:
    #快速排序的分区函数
    def __partition(self,nums:list[int],low:int,high:int) -> int:
        pivot = nums[high]
        i = low - 1
        for j in range(low,high):
            if nums[j] < pivot:
                i += 1
                nums[i],nums[j] = nums[j],nums[i]
        nums[i+1],nums[high] = nums[high],nums[i+1]
        return i+1
    
    #归并排序的合并函数
    def __merge(self,nums:list[int],low:int,mid:int,high:int) -> None:
        temp = []
        i = low
        j = mid + 1
        while i <= mid and j <= high:
            if nums[i] <= nums[j]:
                temp.append(nums[i])  # pyright: ignore[reportUnknownMemberType]
                i += 1
            else:
                temp.append(nums[j])  # pyright: ignore[reportUnknownMemberType]
                j += 1
        while i <= mid:
            temp.append(nums[i])  # pyright: ignore[reportUnknownMemberType]
            i += 1
        while j <= high:
            temp.append(nums[j])  # pyright: ignore[reportUnknownMemberType]
            j += 1
        for p in range(len(temp)):  # pyright: ignore[reportUnknownArgumentType]
            nums[low + p] = temp[p]
    #冒泡排序
    def BubbleSort(self,nums:list[int]) -> None:
        n = len(nums)
        for i in range(0,n - 1):
            for j in range(0,n - i - 1):
                if nums[j] > nums[j + 1]:
                    nums[j],nums[j + 1] = nums[j + 1],nums[j]
    #选择排序
    def SelectSort(self,nums:list[int]) -> None:
        n = len(nums)
        for i in range(n - 1):
            minIndex = i
            for j in range(i + 1,n):
                if nums[j] < nums[minIndex]:
                    minIndex = j
            nums[i],nums[minIndex] = nums[minIndex],nums[i]
    #插入排序
    def InsertSort(self,nums:list[int]) -> None:
        n = len(nums)
        for i in range(0,n):
            current_num = nums[i]
            j = i - 1
            while j >= 0 and nums[j] > current_num:
                nums[j+1] = nums[j]
                j -= 1
            nums[j+1] = current_num
    #快速排序
    def QuickSort(self,nums:list[int],low:int,high:int) -> None:
        if low > high:
            return
        p = self.__partition(nums,low,high)
        self.QuickSort(nums,low,p-1)
        self.QuickSort(nums,p+1,high)
    
    #归并排序
    def MergeSort(self,nums:list[int],low:int,high:int) -> None:
        if low >= high:
            return
        mid = (low + high) // 2
        self.MergeSort(nums,low,mid)
        self.MergeSort(nums,mid+1,high)
        self.__merge(nums,low,mid,high)

#大根堆
class MaxHeap:
    def __init__(self) -> None:
        self.heap:list[int] = []
    #获取父节点索引
    def __parent(self,i:int) -> int:
        return (i-1)//2
    #获取左子节点索引
    def __leftChild(self,i:int) -> int:
        return 2*i + 1
    #获取右子节点索引
    def __rightChild(self,i:int) -> int:
        return 2*i + 2
    #向下调整
    def __heapify(self,i:int) -> None:
        maxIndex = i
        left = self.__leftChild(i)
        right = self.__rightChild(i)
        n = len(self.heap)
        if left < n and self.heap[left] > self.heap[maxIndex]:
            maxIndex = left
        if right < n and self.heap[right] > self.heap[maxIndex]:
            maxIndex = right
        if maxIndex != i:
            self.heap[i],self.heap[maxIndex] = self.heap[maxIndex],self.heap[i]
            self.__heapify(maxIndex)
    #向上调整
    def __siftUp(self,i:int) -> None:
        while i > 0 and self.heap[self.__parent(i)] < self.heap[i]:
            self.heap[i],self.heap[self.__parent(i)] = self.heap[self.__parent(i)],self.heap[i]
            i = self.__parent(i)
    #插入元素
    def insert(self,value:int) -> None:
        self.heap.append(value)
        self.__siftUp(len(self.heap)-1)
    #获取堆顶元素
    def top(self) -> int:
        return self.heap[0]
    #删除堆顶元素
    def pop(self) -> None:
        self.heap[0] = self.heap[-1]
        del self.heap[-1]
        if len(self.heap) != 0:
            self.__heapify(0)
    #判断堆是否为空
    def empty(self) -> bool:
        return len(self.heap) == 0
    #获取堆的大小
    def size(self) -> int:
        return len(self.heap)

    