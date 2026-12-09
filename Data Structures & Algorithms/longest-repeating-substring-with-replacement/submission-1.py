class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        strr= 0
        dic={}
        left = 0
        for i in range(len(s)):
            dic[s[i]]= 1 + dic.get(s[i], 0)
            if (i-left+1 ) - max(dic.values()) <=k:
                strr = max(strr, i-left+1)
            else:
                dic[s[left]] -=1
                left +=1
        return strr



        