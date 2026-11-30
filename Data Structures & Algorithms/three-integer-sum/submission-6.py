class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        asc = sorted(nums)
        arr = []
        for i in range(len(asc) - 2):
            if i > 0 and asc[i]==asc[i-1]:
                    continue 
            if asc[i]> 0:
                break
            l=i+1
            r = len(nums)-1
            # print(l,r,arr)
            while l < r:
                total = asc[i]+asc[l]+ asc[r]
                # print(asc[i],asc[l],asc[r])
                if total == 0:
                    arr.append([asc[i],asc[l],asc[r]])
                    l=l+1
                    while asc[l]==asc[l-1] and l<r:
                        l += 1
                elif total < 0:
                    l = l+1
                elif total>0:
                    r = r-1
        return arr

            
