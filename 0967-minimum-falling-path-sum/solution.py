class Solution(object):
    def minFallingPathSum(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: int
        """
        M, N = len(matrix), len(matrix[0])
        dp = [[float('inf') for _ in range(N)] for _ in range(M)]
        for i in range(N):
            dp[0][i] = matrix[0][i]
        
        for i in range(1, M):
            for j in range(N):
                if j == 0:
                    dp[i][j] = matrix[i][j] + min(dp[i - 1][j], dp[i - 1][j + 1])
                elif j == N - 1:
                    dp[i][j] = matrix[i][j] + min(dp[i - 1][j], dp[i - 1][j - 1])
                else:
                    dp[i][j] = matrix[i][j] + min(dp[i - 1][j], dp[i - 1][j - 1], dp[i - 1][j + 1])
        minSum = float('inf')
        for i in range(N):
            minSum = min(minSum, dp[M - 1][i])
        return minSum        
