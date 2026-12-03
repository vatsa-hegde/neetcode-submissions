class Solution:

    def encode(self, strs: List[str]) -> str:
        # if len(strs) == 0:
        #     return "4#"
        # print(len(strs))
        # result = '3#'.join(strs)
        result = ''
        for s in strs:
            result += str(len(s))+'#'+s
        return result

    def decode(self, s: str) -> List[str]:
        print(s)
        if len(s) == 0:
            return []
        result = []
        i=0
        while i < len(s):
            l = 0
            while s[i] != '#':
                l = l*10 + int(s[i])
                i+=1
            result.append(s[i+1:i+1+l])
            i = i+1+l
        return result




