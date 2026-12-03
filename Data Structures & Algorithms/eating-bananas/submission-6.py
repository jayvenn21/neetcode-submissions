from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 1 4 3 2
        # 9
        # 1 4
        l, r = 1, max(piles)
        res = float('inf')
        while l <= r:
            mid = (l + r) // 2
            k = 0
            for pile in piles:
                k += (int(ceil(pile / mid)))
            if k <= h:
                res = min(res, mid)
                r = mid - 1
            else:
                l = mid + 1
        return res

        