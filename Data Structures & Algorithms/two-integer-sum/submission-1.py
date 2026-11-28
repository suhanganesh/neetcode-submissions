class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for i in range(len(nums)):
            compliment = target - nums[i]
            
            if compliment in values:
                return [values[compliment],i]
            values[nums[i]] = i