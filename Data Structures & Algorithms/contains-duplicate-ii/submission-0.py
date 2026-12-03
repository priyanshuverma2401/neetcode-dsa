class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        freq_map = {}

        for index, ele in enumerate(nums):
            if ele in freq_map:
                if (index - freq_map[ele]) <= k:
                    return True
            freq_map[ele] = index
        
        return False
            