class Solution:
    def secondHighest(self, s: str) -> int:
        digits = {int(ch) for ch in s if ch.isdigit()}

        return sorted(digits)[-2] if len(digits) >= 2 else -1
  