class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for string in strs:
            groups[frozenset(Counter(string).items())].append(string)
        ret_list = []
        for value in groups.values():
            ret_list.append(value)
        return ret_list