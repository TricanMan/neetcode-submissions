class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {nums[0] : 1}
        for i in range(1, len(nums)):
            key = next(iter(count))
            if (key == nums[i]):
                count[key] += 1
            elif (count[key] == 1):
                count.pop(key)
                count[nums[i]] = 1
            else:
                count[key] -= 1
        return next(iter(count))
         