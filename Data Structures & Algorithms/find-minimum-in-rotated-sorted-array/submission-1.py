class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 只要发现一个数字左边的数字比它小，该数字就是最小值
        left = 0
        right = len(nums) - 1
        
        while left < right:
            mid = (left + right) // 2

            if nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
            
        return nums[left]