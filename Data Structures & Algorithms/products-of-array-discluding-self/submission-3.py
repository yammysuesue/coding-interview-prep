# 用前缀积 * 后缀积
# 对每个位置i，左边所有数的乘积叫“前缀积”，右边所有数的乘积叫“后缀积”
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n

        # 第一遍：把每个位置左边的乘积放进 result
        left = 1
        for i in range(n):
            result[i] = left
            left *= nums[i]

        # 第二遍：从右往左，把右边的乘积乘进 result
        right = 1
        for i in range(len(nums) - 1 , -1, -1):
            result[i] *= right
            right *= nums[i]
        
        return result