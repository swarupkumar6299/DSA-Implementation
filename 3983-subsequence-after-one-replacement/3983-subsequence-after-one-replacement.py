class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
    # Complexity: O(n + m), O(1)
        n = len(s)
        m = len(t)

        if n > m:
            return False

        i0, i1 = 0, 0
        for c in t:
            i1 = max(i1 + (i1 < n and s[i1] == c), i0 + 1)
            i0 += (i0 < n and s[i0] == c)

        return i1 >= n