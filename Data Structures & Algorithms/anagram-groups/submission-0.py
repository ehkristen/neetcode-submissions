from collections import defaultdict

class Solution:
    def getCount(self, s: str) -> Dict[str, int]:
        timesSeenS: dict[str, int] = {}
        for l in s:
            if l in timesSeenS:
                timesSeenS[l] += 1
            else :
                timesSeenS[l] = 1
        return timesSeenS

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer: List[List[str]] = []
        allStrings = defaultdict(list)
        groupByCount: dict[int,List[str]] = {}
        for s in strs:
            n = len(s)
            if n in groupByCount:
                groupByCount[n].append(s)
            else:
                groupByCount[n] = [s]
        for count, words in groupByCount.items():
            if len(words) == 1:
                answer.append(words)
            else:
                for w in words:
                    temp = frozenset((self.getCount(w)).items())
                    allStrings[temp].append(w)
        for charCount, words in allStrings.items():
            answer.append(words)

        return answer
            