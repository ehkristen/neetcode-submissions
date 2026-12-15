class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            timesSeen = {}
            for l , m in zip(s , t):
                if l == m:
                    if not timesSeen:
                        timesSeen[l] = 2
                    elif l in timesSeen:
                        curr = timesSeen[l]
                        timesSeen[l] = (curr + 2)
                    else:
                        timesSeen[l] = 2
                else:
                    if not timesSeen:
                        timesSeen[l] = 1
                        timesSeen[m] = 1
                    else:
                        if l in timesSeen:
                            currL = timesSeen[l]
                            timesSeen[l] = currL + 1
                        else:
                            timesSeen[l] = 1
                        if m in timesSeen:
                            currM = timesSeen[m]
                            timesSeen[m] = currM + 1
                        else:
                            timesSeen[m] = 1
            for key, value in timesSeen.items():
                if (value % 2) != 0:
                    return False
                if key not in s:
                    return False
                if key not in t:
                    return False
            return True



        