class Solution:
    def minimumRemoval(self, beans: list[int]) -> int:
        n = len(beans)
        beans.sort()
        rsum = [bean for bean in beans]

        for idx in range(n-2, -1, -1):
            rsum[idx] = rsum[idx+1] + beans[idx]
        

        lsum = 0
        res = sum(beans)

        for idx in range(n-1):
            res = min(res, lsum + rsum[idx + 1] - (beans[idx] * (n - idx - 1)))
            lsum += beans[idx]
        
        res = min(res, lsum)

        return res
