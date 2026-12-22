from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s).values()
        n = len(count)
        if n <= k:
            return 0
        else:
            return sum(sorted(count)[:n - k])