class Solution(object):
    def distributeCandies(self, candyType):
        s=len(set(candyType))
        n=len(candyType)
        return n/2 if n/2<s else s