from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d=defaultdict(set)
        for x,y in mappings:
            d[x].add(y)
        ls=len(sub)
        l=len(s)
        count=0
        j=0
        k=0
        while k<l:
            i=k
            count=0
            for j in range(ls):
                if i<l and (sub[j]==s[i] or s[i] in d[sub[j]]):
                    i+=1
                    count+=1
                else:
                    count=0
                    break
            if count==ls:
                return True
            k+=1
        return False
        