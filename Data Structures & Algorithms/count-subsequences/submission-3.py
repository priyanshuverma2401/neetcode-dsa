class Solution:
    def matchSub(self, index1, index2, s, t, dp):
        if index2 >= len(t):
            return 1
        if index1 >= len(s):
            return 0
        
        if dp[index1][index2] != -1: return dp[index1][index2]
        
        count = 0
        # when both character matches
        if s[index1] == t[index2]:
            count += self.matchSub(index1+1, index2+1, s, t, dp)
        count += self.matchSub(index1+1, index2, s, t, dp)

        dp[index1][index2] = count
        return dp[index1][index2]


    def numDistinct(self, s: str, t: str) -> int:
        if not t:
            return 1
        if not s:
            return 0

        dp = [[-1 for _ in range(len(t))] for _ in range(len(s))]
        return self.matchSub(0, 0, s, t, dp)
        