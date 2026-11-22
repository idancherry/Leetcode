class Solution(object):
    def countSegments(self, s):
        return len([x for x in s.split(" ") if x.strip()])