class Solution(object):
    def reverseWords(self, s):
        l=s.split(" ")
        new=""
        for i in l:
            new+=i[::-1]+" "
        return new[:-1]