class Solution(object):
    def findRelativeRanks(self, score):
        dic={}
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        length = len(score)
        for i in range(length):
            dic[score[i]]=i
        score.sort(reverse=True)
        answer=[0]*length
        for i in range(length):
            if i<3:
                answer[dic[score[i]]]=medals[i]
            else:
                answer[dic[score[i]]]=str(i+1)
        return answer