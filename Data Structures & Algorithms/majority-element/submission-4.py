class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = nums[0]
        count = {majority: 1}
        for i in range(1, len(nums)):
            curr = nums[i]
            prev = nums[i-1]
            if (curr == majority):
                count[majority] += 1
            else:
                if (curr == prev):
                    count[majority] -= 1
                if (count[majority] == 0):
                    majority = curr
                    count = {majority: 1}
                    
        return majority

