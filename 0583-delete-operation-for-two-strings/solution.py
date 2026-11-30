class Solution(object):
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        # just M - LCS(w1, w2) + N - LCS
        M, N = len(word1), len(word2)
         
        # LCS algo
        
        dp = [[0 for _ in range(M + 1)] for _ in range(N + 1)]

        highest = 0

        for i in range(1, N + 1):
            for j in range(1, M + 1):
                if word1[j - 1] == word2[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                    highest = max(highest, dp[i][j])
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return M + N - 2 * highest
