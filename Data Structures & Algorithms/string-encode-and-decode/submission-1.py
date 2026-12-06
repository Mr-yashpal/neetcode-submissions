class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "acx"
        elif strs == [""]:
            return "vbn"
        else:
            return "space__space".join(strs)

    def decode(self, s: str) -> List[str]:
        if s == "acx":
            return []
        elif s == "vbn":
            return [""]
        else:
            return s.split("space__space")
