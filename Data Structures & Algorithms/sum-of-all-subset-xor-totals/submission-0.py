class Solution:
    def findXor(self, nums, index, currentxor):
        if index >= len(nums):
            self.res += currentxor
            return 

        # decision to take current index element
        currentxor ^= nums[index]
        self.findXor(nums, index+1, currentxor)
        currentxor ^= nums[index]

        # decision to not take the current ele
        self.findXor(nums, index+1, currentxor)
        
    def subsetXORSum(self, nums: List[int]) -> int:
        self.res = 0
        self.findXor(nums, 0, 0)
        return self.res
        