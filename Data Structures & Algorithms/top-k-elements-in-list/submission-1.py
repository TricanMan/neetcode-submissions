class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums) # O(N) avg time, O(N) worst case space
        max_freq = max(count.values()) # O(N) time
        freq = [[] for _ in range(max_freq+1)] # O(N) time
        for key, value in count.items(): # O(N) time + space
            freq[value].append(key) 
        i = 0 # O(1) time + space
        output = []
        for value in reversed(freq):
            for key in value:
                output.append(key)
                if (len(output) == k):
                    return output