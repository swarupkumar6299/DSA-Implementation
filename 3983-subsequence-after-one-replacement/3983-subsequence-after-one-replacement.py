class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        INF = m + 1
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                for k in range(i + 1, n + 1):
                    pre[k] = INF
                break
            j += 1
            pre[i + 1] = j
        if pre[n] <= m:
            return True

        suf = [0] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                for k in range(i + 1):
                    suf[k] = -1
                break
            suf[i] = j
            j -= 1

        for i in range(n):
            if pre[i] <= m and suf[i + 1] >= 0 and pre[i] < suf[i + 1]:
                return True
        return False