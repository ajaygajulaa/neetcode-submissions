class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lenn = 0
        strr = ""
        for i in s:
            if (i in strr):
                strr = strr.split(i)[1] + i
            else:
                strr += i
                lenn = max(lenn, len(strr))
        return lenn


        