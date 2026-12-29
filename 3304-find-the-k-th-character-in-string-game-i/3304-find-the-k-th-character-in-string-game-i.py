class Solution:
    def kthCharacter(self, k: int) -> str:
        s ="a"
        while len(s)<k:
            next_part=""

            for ch in s:
                if ch=="z":
                    next_part += "a"
                else:
                    next_part += chr(ord(ch)+1)

            s+=next_part

        return s[k-1]