class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        for s in strs:
            code += str(len(s))
            code += ('¡')
            code += (s)
        return code

    def decode(self, s: str) -> List[str]:
        findLen = True
        length = 0
        temp = ""
        output = []
        for char in s:
            if (char != '¡'):
                if (findLen == True):
                    temp += (char)
                elif (findLen != True):
                    if length > 1:
                        temp += (char)
                        length -= 1
                    elif length == 1:
                        temp += (char)
                        output.append(temp)
                        findLen = True
                        temp = ""
                        length = 0
                        
            else:
                findLen = False
                length = int(temp)
                temp = ""
                if length == 0:
                    output.append("")
                    findLen = True
                    temp = ""

        return output

            

            


