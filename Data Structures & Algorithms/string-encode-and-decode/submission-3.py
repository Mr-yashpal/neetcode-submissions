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
            length = ""

            while s[i] != '#':
                length += s[i]
                i += 1
            else:
                i += 1

            length = int(length)
            strs.append(s[i : i + length])
            i += length

        return strs
