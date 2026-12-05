class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count_set = set()
        left = 0
        max_subarray = 0

        for right in range(len(s)):
            while s[right] in count_set:
                count_set.remove(s[left])
                left+=1
            
            count_set.add(s[right])
            max_subarray = max(max_subarray, (right - left) + 1)
        return max_subarray
