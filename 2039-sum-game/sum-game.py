class Solution:
    def sumGame(self, num: str) -> bool:
        n = len(num)
        left = 0
        right = 0
        lq = 0
        rq = 0

        for idx in range(n//2):
            if num[idx] == '?':
                lq += 1
            else:
                left += ord(num[idx]) - ord('0')

        for idx in range(n//2, n):
            if num[idx] == '?':
                rq += 1
            else:
                right += ord(num[idx]) - ord('0')
        
        if (lq + rq) % 2 == 1:
            return True
        
        if (left > right and lq >= rq) or (right > left and rq >=lq):
            return True
        
        diff = abs(right - left)
        chance = abs(lq - rq)

        if (chance * 9)//2 == diff:
            return False
        else:
            return True