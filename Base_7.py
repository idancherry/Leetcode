class Solution(object):
    def convertToBase7(self, num):
        isneg = num<0
        if isneg:
            num=-num
        pow = 1
        exp = 0
        s=0
        while pow*7<=num:
            pow*=7
            exp+=1
        while exp>=0:
            if pow>num:
                s*=10
            else:
                sub = num//pow
                rem = num%pow
                num = rem
                s*=10
                s+=sub
            exp-=1
            pow/=7
        return str(s) if not isneg else str(-s)