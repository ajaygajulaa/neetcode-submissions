class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = len(height)-1
        maxi = height[0]
        maxj = height[-1]
        water = 0
        while i < j:
            if height[i]< height[j]:
                i += 1
                maxi = max(height[i],maxi )
                water = water+ (maxi-height[i])
            else:
                j-=1
                maxj = max(height[j], maxj)
                water = water+(maxj-height[j])
        return water
                

        