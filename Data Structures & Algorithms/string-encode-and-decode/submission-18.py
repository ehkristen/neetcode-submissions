class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        for s in strs:
            code += f'{s}*%*'
        return code

    def decode(self, s: str) -> List[str]:
        return s.split('*%*') [:len(s.split('*%*'))-1]

            

            


