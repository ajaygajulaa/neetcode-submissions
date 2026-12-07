class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lenn = 0
        dicc = {}
        left = 0
        for i, val in enumerate(s):
            if val in dicc and dicc[val]>=left:
                left = dicc[val]+1
            
            dicc[val] = i
            lenn = max(lenn, i-left+1)
        return lenn


        