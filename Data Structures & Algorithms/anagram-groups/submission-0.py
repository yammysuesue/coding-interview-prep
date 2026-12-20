class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = [] # 第一次见这种 key，建一个空小组

            groups[key].append(word) # 把单词放进小组

        return list(groups.values()) # 取出所有小组