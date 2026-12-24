class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)
        for string in strs:
            grouped[tuple(sorted(string))].append(string)
        return list(grouped.values())
