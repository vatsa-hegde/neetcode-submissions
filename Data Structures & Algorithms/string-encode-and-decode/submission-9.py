class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "4#"
        # print(len(strs))
        result = '3#'.join(strs)
        return result

    def decode(self, s: str) -> List[str]:
        # print(s)
        if s == "4#":
            return []
        return s.split('3#')


