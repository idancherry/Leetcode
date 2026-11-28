class Solution(object):
    def licenseKeyFormatting(self, s, k):
        s = s.replace("-","").upper()
        acc=""
        l=len(s)

        for i in range(l):
            if (i+1)%k==0 and i!=l-1:
                acc="-"+s[l-i-1]+acc
            else:
                acc=s[l-i-1]+acc

        return acc