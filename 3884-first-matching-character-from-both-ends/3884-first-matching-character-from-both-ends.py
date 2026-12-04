class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        naga=len(s)
        for poojith in range(naga):
            raju=s[poojith]
            rani=s[naga-poojith-1]
            if raju==rani:
                kings=poojith
                return kings
        return -1