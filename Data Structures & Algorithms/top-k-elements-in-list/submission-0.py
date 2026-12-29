class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        freq = [[] for _ in range(max(counts.values()) + 1)]
        for key, value in counts.items():
            freq[value].append(key)
        out = []
        i = 0
        for count in reversed(freq):
            for num in count:
                if (len(out) == k):
                    break
                out.append(num)
                
                
        return out