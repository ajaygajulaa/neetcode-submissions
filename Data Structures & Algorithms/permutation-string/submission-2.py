class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lenn= len(s2);
        lens1= len(s1)
        left= 0
        right =len(s1)-1
        sorteds1 = "".join(sorted(s1))
        
        while right < lenn:
            soteds2 = "".join(sorted(s2[left:right+1]))
            # print(sorteds1,"sorted s1")
            # print(soteds2, "sorteds2")
            if sorteds1 == soteds2:
                return True
            else:
                left +=1
                right +=1
        return False

    
        # if len(s1)> len(s2):
        #     return False
        # tempstr= s1
        # for i in s2:
        #     if len(tempstr)==0:
        #         return True
        #     if i not in tempstr:
        #         # print(tempstr,"if state")
        #         tempstr= s1
        #     else:
        #         # print(tempstr)
        #         tempstr=tempstr.replace(i, "", 1)
        #         # print(tempstr, "after else")

        # return False
                

        