class Solution(object):
    def findWords(self, words):
        keyboard=[{'q','w','e','e','r','t','y','u','i','o','p'},
                    {'a','s','d','f','g','h','j','k','l'},
                    {'z','x','c','v','b','n','m'}]
        l=[]
        for word in words:
            if len(word)==1:
                l.append(word)
                continue
            word_low = word.lower()
            for i in range(3):
                if word_low[0] in keyboard[i]:
                    ind = i
                    break
            length = len(word)
            for i in range(1,length):
                if word_low[i] not in keyboard[ind]:
                    break
                else:
                    if i==length-1:
                        l.append(word)
        return l