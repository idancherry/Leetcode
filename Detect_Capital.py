class Solution(object):
    def detectCapitalUse(self, word):
        length = len(word)
        if length<2:
            return True
        first = word[0].isupper()
        second = word[1].isupper()
        
        if not first and second:
            return False
        
        elif first and second:
            for i in range(2, length):
                if word[i].islower():
                    return False
            return True
        
        else:
            for i in range(2, length):
                if word[i].isupper():
                    return False
            return True