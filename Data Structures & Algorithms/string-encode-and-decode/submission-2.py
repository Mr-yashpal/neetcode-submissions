class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for x in strs:
            s += (str(len(x)) + "#" + x)
        return s

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            strs.append(s[i + 2 : i + int(s[i]) + 2])
            i += int(s[i]) + 2

        return strs