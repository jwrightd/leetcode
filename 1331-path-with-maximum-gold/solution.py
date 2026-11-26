class Solution(object):
    def getMaximumGold(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        highest = 0
        M, N = len(grid), len(grid[0])

        def dfs(i, j):

            tot = grid[i][j]

            best = 0
            for y, x in [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]:
                if 0 <= y < M and 0 <= x < N and grid[y][x] != 0:
                    tmp = grid[y][x]
                    grid[y][x] = 0
                    best = max(best, tmp + dfs(y, x))
                    grid[y][x] = tmp
            return best



        for i in range(M):
            for j in range(N):
                if grid[i][j] != 0:
                    tmp = grid[i][j]
                    grid[i][j] = 0
                    highest = max(tmp + dfs(i, j), highest)
                    grid[i][j] = tmp
        
        return highest
