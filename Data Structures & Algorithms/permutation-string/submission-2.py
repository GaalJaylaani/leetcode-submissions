class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = {}
        count2 = {}
        l = 0
        for c in s1:
            count1[c] = count1.get(c, 0) + 1
        for r in range(len(s2)):
            count2[s2[r]] = count2.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                count2[s2[l]] -= 1
                if count2[s2[l]] == 0:
                    del count2[s2[l]]
                l += 1

            if count1 == count2 and (r - l + 1) <= len(s1):
                return True
        return False

        