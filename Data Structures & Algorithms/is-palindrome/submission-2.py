class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l = 0
        r = len(s) - 1
        while l < r:
            print(f"{s[l]=}")
            if not s[l].isalnum():
                l += 1
                print(f"{l=}")
                continue
            
            print(f"{s[r]=} is {s[r].isalnum()=}")
            if not s[r].isalnum():
                r -= 1
                print(f"{r=}")
                continue
            
            if s[l].upper() != s[r].upper():
                break
            l += 1
            r -= 1
        
        print(f"#{l=} {r=}")
        if l >= r:
            return True
        else:
            return False
            