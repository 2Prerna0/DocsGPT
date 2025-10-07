class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1.0
        n1 = n
        if n1  < 0:
            n1 = -1 * n1 
        while n1:
            if n1% 2:  
                ans = ans * x
                n1 = n1 - 1
            else:
                 x = x * x
                 n1 = n1 // 2
        if n < 0:
            ans = 1.0 / ans
        return ans 
