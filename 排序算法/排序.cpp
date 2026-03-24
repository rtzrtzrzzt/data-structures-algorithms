#include <vector>
using namespace std;

//排序算法
class Sort{
private:
    //快速排序的分区函数
    int partition(vector<int>& nums,int low,int high){
        int pivot = nums[high];
        int i = low - 1;
        for(int j = low;j < high;j++){
            if(nums[j] < pivot){
                i++;
                swap(nums[i],nums[j]);
            }
        }
        swap(nums[i+1],nums[high]);
        return i+1;
    }
    
    //归并排序的合并函数
    void merge(vector<int>& nums,int low,int mid,int high){
        vector<int> temp(high - low + 1);
        int i = low;
        int j = mid + 1;
        int k = 0;
        while(i <= mid && j <= high){
            if(nums[i] <= nums[j]){
                temp[k] = nums[i];
                i++;
            }else{
                temp[k] = nums[j];
                j++;
            }
            k++;
        }
        while(i <= mid){
            temp[k] = nums[i];
            i++;
            k++;
        }
        while(j <= high){
            temp[k] = nums[j];
            j++;
            k++;
        }
        for(int p = 0;p < temp.size();p++){
            nums[low + p] = temp[p];
        }
    }
    
public:
    //冒泡排序
    void BubbleSort(vector<int>& nums){
        int n = nums.size();
        for(int i = 0;i < n - 1;i++){
            for(int j = 0;j < n - i - 1;j++){
                if(nums[j] > nums[j+1]){
                    swap(nums[j],nums[j+1]);
                }
            }
        }
    }
    //选择排序
    void SelectSort(vector<int>& nums){
        int n = nums.size();
        for(int i = 0;i < n - 1;i++){
            int minIndex = i;
            for(int j = i + 1;j < n;j++){
                if(nums[j] < nums[minIndex]){
                    minIndex = j;
                }
            }
            swap(nums[i],nums[minIndex]);
        }
    }
    //插入排序
    void InsertSort(vector<int>& nums){
        int n = nums.size();
        for(int i = 0;i < n;i++){
            int current_num = nums[i];
            int j = i - 1;
            while(j >= 0 && nums[j] > current_num){
                nums[j+1] = nums[j];
                j--;
            }
            nums[j+1] = current_num;
        }
    }
    //快速排序
    void QuickSort(vector<int>& nums,int low,int high){
        if(low > high){
            return;
        }
        int p = partition(nums,low,high);
        QuickSort(nums,low,p-1);
        QuickSort(nums,p+1,high);
    }
    
    //归并排序
    void MergeSort(vector<int>& nums,int low,int high){
        if(low >= high){
            return;
        }
        int mid = (low + high) / 2;
        MergeSort(nums,low,mid);
        MergeSort(nums,mid+1,high);
        merge(nums,low,mid,high);
    }
};

//大根堆
class MaxHeap{
private:
    vector<int> heap;
    //获取父节点索引
    int  parent(int i){
        return (i-1)/2;
    }
    //获取左子节点索引
    int leftChild(int i){
        return 2*i + 1;
    }
    //获取右子节点索引
    int rightChild(int i){
        return 2*i + 2;
    }
    //向下调整
    void heapify(int i){
        int maxIndex = i;
        int left = leftChild(i);
        int right = rightChild(i);
        int n = heap.size();
        if(left < n && heap[left] > heap[maxIndex]){
            maxIndex = left;
        }
        if(right < n && heap[right] > heap[maxIndex]){
            maxIndex = right;
        }
        if(maxIndex != i){
            swap(heap[i],heap[maxIndex]);
            heapify(maxIndex);
        }
    }
    //向上调整
    void siftUp(int i){
        while(i > 0 && heap[parent(i)] < heap[i]){
            swap(heap[parent(i)],heap[i]);
            i = parent(i);
        }
    }
public:
    //插入元素
    void insert(int value){
        heap.push_back(value);
        siftUp(heap.size()-1);
    }
    //获取堆顶元素
    int top(){
        return heap[0];
    }
    //删除堆顶元素
    void pop(){
        heap[0] = heap.back();
        heap.pop_back();
        if(!heap.empty()){
            heapify(0);
        }
    }
    //判断堆是否为空
    bool empty(){
        return heap.empty();
    }
    //获取堆的大小
    int size(){
        return heap.size();
    }
};