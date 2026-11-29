class Solution:
    def countWays(self, nums, index, pathSum, target, dp):
        if index >= len(nums):
            if pathSum == target: return 1
            return 0
        
        if (index, pathSum) in dp: return dp[(index, pathSum)]
        
        # decision to add the current number
        add = self.countWays(nums, index+1, pathSum + nums[index], target, dp)
        not_add = self.countWays(nums, index+1, pathSum - nums[index], target, dp)

        dp[(index, pathSum)] = (add + not_add)
        return dp[(index, pathSum)]
    
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        return self.countWays(nums, 0, 0, target, dp)
        