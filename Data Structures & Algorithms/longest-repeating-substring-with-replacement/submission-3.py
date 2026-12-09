class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        strr= 0
        dic={}
        max_freq=0
        left = 0
        for i in range(len(s)):
            dic[s[i]]= 1 + dic.get(s[i], 0)
            max_freq = max(max_freq, dic[s[i]])
            if (i-left+1 ) - max_freq > k:
                dic[s[left]] -=1
                left +=1
            strr = max(strr, i-left+1)  
        return strr



        