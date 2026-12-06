class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(x)}#{x}" for x in strs)

    def decode(self, s: str) -> List[str]:
        strs = []
        start = 0
        while start < len(s):
            length = ""

            j = s.find("#", start)
            length = int(s[start:j])
            
            start = j + 1
            strs.append(s[start : start + length])
            start += length

        return strs
