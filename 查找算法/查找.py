#查找
class Search:
    #二分查找
    def binarySearch(self,nums:list[int],target:int) -> bool:
        left = 0
        right = len(nums) - 1
        while left<=right:
            mid = (left + right) // 2
            if nums[mid]==target:
                return True
            if nums[mid]<target:
                left = mid + 1
            else:
                right = mid - 1
        return False