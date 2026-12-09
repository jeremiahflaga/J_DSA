#####################
# Leetcode 509 Fibonacci Number
# https://leetcode.com/problems/fibonacci-number/description/

# Dec 9, 2026
# Start: 9:40 PM

# 

# End: 9:55 PM
# Submission Link: 
#####################


import unittest

class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        
        return self.fib(n-1) + self.fib(n-2)


        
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
