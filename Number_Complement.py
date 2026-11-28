class Solution(object):
    def findComplement(self, num):
        s=bin(num)[2:]
        
        acc=0
        pow=1
        for i in range(len(s)):
            if s[len(s)-1-i]=='0':
                acc+=pow
            pow*=2
        return acc