class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l = 0
        r = len(s) - 1
        while l < r:
            print(f"{s[l]=}")
            if not ((ord(s[l]) >= ord('a') and ord(s[l]) <= ord('z')) or (ord(s[l]) >= ord('0') and ord(s[l]) <= ord('9')) or (ord(s[l]) >= ord('A') and ord(s[l]) <= ord('Z'))):
                l += 1
                print(f"{l=}")
                continue
            
            print(f"{s[r]=}")
            if not ((ord(s[r]) >= ord('a') and ord(s[r]) <= ord('z')) or (ord(s[r]) >= ord('0') and ord(s[r]) <= ord('9')) or (ord(s[r]) >= ord('A') and ord(s[r]) <= ord('Z'))):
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
            