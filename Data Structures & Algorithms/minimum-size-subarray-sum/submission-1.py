class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left, right = 0, 0
        ans = float("infinity")
        total = 0
        while right < len(nums):
            if total >= target:
                while left <= right and total >= target:
                    total -= nums[left]
                    ans = min(ans, (right-left) + 1)
                    left+=1
                right+=1
            
            if right < len(nums): total += nums[right]
            if total < target:
                right+=1
        
        return ans if ans != float("infinity") else 0
            

        