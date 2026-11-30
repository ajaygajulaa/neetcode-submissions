class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        asc = sorted(nums)
        arr = []
        for i in range(len(asc) - 2):
            if i > 0 and asc[i] == asc[i - 1]:
                continue
            l = i + 1
            r = len(asc) - 1
            while l < r:
                total = asc[i] + asc[l] + asc[r]
                if total == 0:
                    arr.append([asc[i], asc[l], asc[r]])
                    while l < r and asc[l] == asc[l + 1]:
                        l += 1
                    while l < r and asc[r] == asc[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
                elif total > 0:
                    r -= 1
                else:
                    l += 1
        return arr
