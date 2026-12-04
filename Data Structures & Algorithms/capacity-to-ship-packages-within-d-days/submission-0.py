class Solution:
    def countDays(self, weights, target):
        count = 1
        total = 0
        right = 0
        while right < len(weights):
            total += weights[right]

            if total > target:
                count+=1
                total-=weights[right]
                right-=1
                total = 0
            right+=1
        return count

    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        min_cap = max(weights)

        while left <= right:
            mid = (left + right) // 2
            res = self.countDays(weights, mid)
            if res  <= days:
                min_cap = mid
                right = mid-1
            else:
                left = mid+1
        
        return min_cap
        