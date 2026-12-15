class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)

        while lo <= hi:
            k = (lo + hi) // 2
            total = 0
            for p in piles:
                total += math.ceil(float(p) / k)
            if total <= h:
                res = k
                hi = k - 1
            else:
                lo = k + 1
        return res