class Solution(object):
    def minChanges(self, s):
        """
        :type s: str
        :rtype: int
        """
        # just greedy on blocks of 2?
        tot = 0
        N = len(s)
        for i in range(N//2):
            start = 2 * i
            tot = tot + 1 if s[start] != s[start + 1] else tot
        return tot
