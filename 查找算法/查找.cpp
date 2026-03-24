#include <vector>
using namespace std;

//查找
class Search{
public:
    //二分查找
    bool binarySearch(vector<int>& nums, int target){
        int left = 0;
        int right = nums.size() - 1;
        while(left<=right){
            int mid = (left + right) / 2;
            if(nums[mid]==target){
                return true;
            }
            if(nums[mid]<target){
                left = mid + 1;
            }else{
                right = mid - 1;
            }
        }
        return false;
    }
};