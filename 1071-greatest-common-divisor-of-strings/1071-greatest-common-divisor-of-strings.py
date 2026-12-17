class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        
        len1 = len(str1)
        len2 = len(str2)

        # Step 1 Find the candidate (gcd) that divide both string
        for i in range(min(len1, len2), 0, -1):
            if len1 % i == 0 and len2 % i == 0:
                g = i
                break

        # Step 2. Verify whether the same when multiply
        candidate = str1[:g]

        if candidate * (len1 // g) == str1 and candidate * (len2 // g) == str2:
            return candidate
        else:
            return ""
        