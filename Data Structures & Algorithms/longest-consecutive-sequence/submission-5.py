# 只从“连续序列的起点”开始往后数
# 如果数字 num 存在，但 num - 1 不存在，那 num 就是一个连续序列的起点
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 1.转成集合，自动去重，且查找是O(1)
        num_set = set(nums)
        longest = 0

        # 2.遍历集合中的每个数
        for num in num_set:
            # 只有当 num 是序列起点（前一个数不存在）时，才开始往后数
            if num - 1 not in num_set:
                current_num = num
                current_length = 1

                # 只要后一个数在集合里，就继续延长
                while current_num + 1 in num_set:
                    current_length += 1
                    current_num += 1

                # 更新最大长度
                longest = max(longest, current_length)

        return longest

