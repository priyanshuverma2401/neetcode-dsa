class Solution:
    def checkInterleave(self, ind1, ind2, ind3, s1, s2, s3, dp):
        if ind1 >= len(s1) and ind2 >= len(s2):
            return True
        
        if dp[ind1][ind2] is not None:
            return dp[ind1][ind2]

        if ind1 < len(s1) and s1[ind1] == s3[ind3]:
            if self.checkInterleave(ind1+1, ind2, ind3+1, s1, s2, s3, dp):
                dp[ind1][ind2] = True
                return dp[ind1][ind2]
        
        if ind2 < len(s2) and s2[ind2] == s3[ind3]:
            if self.checkInterleave(ind1, ind2+1, ind3+1, s1, s2, s3, dp):
                dp[ind1][ind2] = True
                return dp[ind1][ind2]
        
        dp[ind1][ind2] = False
        return dp[ind1][ind2]


    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        
        dp = [
            [None for _ in range(len(s2)+1)] for _ in range(len(s1)+1)
        ]

        return self.checkInterleave(0, 0, 0, s1, s2, s3, dp)
        