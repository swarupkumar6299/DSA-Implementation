class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        hash={}
        for i,j in edges:
            if i not in hash:
                hash[i]=1
            else:
                hash[i]+=1
            if j not in hash:
                hash[j]=1
            else:
                hash[j]+=1
        max=0
        cnt=0
        for i in hash:
            if hash[i]>cnt:
                max=i
                cnt=hash[i]
        return max