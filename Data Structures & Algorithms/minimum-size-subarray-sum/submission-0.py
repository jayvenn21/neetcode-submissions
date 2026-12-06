class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if sum(nums) < target:
            return 0
        i = 0
        j = 0
        res = float('inf')
        total = 0
        while j < len(nums):
            total += nums[j]
            while total >= target:
                res = min(j - i + 1, res)
                total -= nums[i]
                i += 1
            j += 1
        return res
            
