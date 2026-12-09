class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        count = {}
        result = []
        
        for c in p:
            count[c] = count.get(c, 0) + 1
        
        l = 0

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) - 1

            if r - l + 1 > len(p):
                count[s[l]] += 1
                l += 1

            if r - l + 1 == len(p) and all(v == 0 for v in count.values()):
                result.append(l)


        return result