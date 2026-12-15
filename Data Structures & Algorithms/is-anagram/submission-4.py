class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            timesSeenS = {}
            timesSeenT = {}
            for l , m in zip(s , t):
                    if l in timesSeenS:
                        timesSeenS[l] += 1
                    else :
                        timesSeenS[l] = 1
                    if m in timesSeenT:
                        timesSeenT[m] += 1
                    else:
                        timesSeenT[m] = 1
            return timesSeenS == timesSeenT



        