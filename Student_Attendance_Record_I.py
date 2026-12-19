class Solution(object):
    def checkRecord(self, s):
        length = len(s)
        absent = False
        for i in range(length):
            if s[i]=="A":
                if not absent:
                    absent = True
                else:
                    return False
            elif s[i]=="L":
                if length-i>2:
                    if s[i+1]=="L" and s[i+2]=="L":
                        return False
        return True