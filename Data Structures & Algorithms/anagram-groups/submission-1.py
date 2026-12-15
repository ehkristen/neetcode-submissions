class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana = {}
        for i in strs:
            tup = tuple(sorted(i))
            if tup in ana:
                ana[tup].append(i)

            else:
                ana[tup] = [i]

        return list(ana.values())
                
            