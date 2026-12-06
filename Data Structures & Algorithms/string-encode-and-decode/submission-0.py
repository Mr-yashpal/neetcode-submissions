class Solution:

    def encode(self, strs: List[str]) -> str:
        return "space__space".join(strs)

    def decode(self, s: str) -> List[str]:
        return s.split("space__space")
