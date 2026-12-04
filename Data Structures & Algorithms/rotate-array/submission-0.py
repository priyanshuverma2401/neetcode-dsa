class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        ans = [-1 for _ in range(len(nums))]
        n = len(nums)

        for index, value in enumerate(nums):
            ans[(index + k) % n] = value

        for i in range(len(nums)):
            nums[i] = ans[i]
        
        return nums
        

        