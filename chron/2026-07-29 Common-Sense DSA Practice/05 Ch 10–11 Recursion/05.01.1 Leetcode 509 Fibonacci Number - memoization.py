#####################
# Leetcode 509 Fibonacci Number
# https://leetcode.com/problems/fibonacci-number/description/

# Dec 9, 2026
# Start: 9:58 PM

# My previous solution is taking too long compared to submissions by others.
#   - use memoization as optimization

# End: 10:13 
# Submission Link: https://leetcode.com/problems/fibonacci-number/submissions/2213222215/
#####################


import unittest

class Solution:

    def __init__(self):
        self.mem = {}
        self.mem[0] = 0
        self.mem[1] = 1

    def fib(self, n: int) -> int:
        if self.mem.get(n) is not None:
            return self.mem.get(n)
                
        fib_res = self.fib(n-1) + self.fib(n-2)
        self.mem[n] = fib_res
        return fib_res


        
#####################


class Tests(unittest.TestCase):
  
    def __init__(self, *args, **kwargs):
        unittest.TestCase.__init__(self, *args, **kwargs) 

    def test_0(self):
        soln = Solution()
        result = soln.fib(0)
        self.assertEqual(result, 0)

    def test_1(self):
        soln = Solution()
        result = soln.fib(1)
        self.assertEqual(result, 1)

    def test_2(self):
        soln = Solution()
        result = soln.fib(2)
        self.assertEqual(result, 1)

    def test_3(self):
        soln = Solution()
        result = soln.fib(3)
        self.assertEqual(result, 2)

    def test_4(self):
        soln = Solution()
        result = soln.fib(4)
        self.assertEqual(result, 3)

    def test_5(self):
        soln = Solution()
        result = soln.fib(5)
        self.assertEqual(result, 5)

    def test_6(self):
        soln = Solution()
        result = soln.fib(6)
        self.assertEqual(result, 8)





if __name__ == '__main__':
  unittest.main()
