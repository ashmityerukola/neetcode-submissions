class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numdict = {}
        for i, n in enumerate(nums):
            numdict[n] = i
        
        for i, n in enumerate(nums):
            goal = target - n
            if goal in numdict and i != numdict[goal]:
                return [i, numdict[goal]]