class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        for s in strs:
            code += str(len(s))
            code += ('¡')
            code += (s)
        print(code)
        return code

    def decode(self, s: str) -> List[str]:
        findLen = True
        length = 0
        num = ""
        word = ""
        output = []
        for char in s:
            if (char != '¡'):
                if (findLen == True):
                    num += (char)
                elif (findLen != True):
                    if length > 1:
                        word += (char)
                        length -= 1
                    elif length == 1:
                        word += (char)
                        output.append(word)
                        findLen = True
                        word = ""
                        length = 0
                        
            else:
               
                findLen = False
                print(num)
                length = int(num)
                num = ""
                if length == 0:
                    output.append("")
                    findLen = True
                    word = ""

        return output

            

            


