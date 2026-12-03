class Solution:
    def findClosestElements(self, nums: List[int], k: int, x: int) -> List[int]:
        min_heap = []
        heapq.heapify(min_heap)
        ans = []

        for ele in nums:
            heapq.heappush(min_heap, (abs(ele - x), ele))
        
        while k and min_heap:
            key, val = heapq.heappop(min_heap)
            ans.append(val)
            k-=1
        
        return sorted(ans)
