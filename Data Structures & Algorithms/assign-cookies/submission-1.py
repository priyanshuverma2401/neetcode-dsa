class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        greed = sorted(g) #left pointer will point to this
        size = sorted(s) #right pointer will point to this

        left, right, count = 0, 0, 0

        while left  < len(greed) and right < len(size):
            if greed[left] <= size[right]:
                left+=1
                right+=1
                count+=1
                print(f"count: {count}")
            elif size[right] < greed[left]:
                right+=1
        return count

            

        