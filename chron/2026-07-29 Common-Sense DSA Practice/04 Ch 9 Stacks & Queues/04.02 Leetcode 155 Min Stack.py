#####################
# Leetcode 155 Min Stack
# https://leetcode.com/problems/min-stack/description/

# Dec 1, 2026
# Start: 9:35 PM

# use stack for both main container and the container for min values
#   for every value <= current min, push to minValues stack
#   for every pop(), check if popped value is equal to top of minValues stack, and if it is, pop from the minValues stack too

# Test cases:
# mainStack = [-2, -2, 0, -3, -2]
# minStack = [-2,-2,-3]


# End: 10:10 PM 
# Submission Link: https://leetcode.com/problems/min-stack/submissions/2207224322/
#####################


import unittest
from collections import deque # use deque for stack

class MinStack:

    def __init__(self):
        self.mainStack = deque()
        self.minStack = deque()


    def push(self, value: int) -> None:
        self.mainStack.append(value)
        if len(self.minStack) > 0:
            minVal = self.minStack[-1]
            if value <= minVal:
                self.minStack.append(value)
        else: # if minStack is empty
            self.minStack.append(value)


    def pop(self) -> None:
        # Contraint: pop will always be called on a non-empty stack
        poppedVal = self.mainStack.pop()

        minVal = self.minStack[-1]
        if poppedVal == minVal:
            self.minStack.pop()
        

    def top(self) -> int:
        return self.mainStack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
           
minStack = MinStack()
minStack.push(-2)
minStack.push(-2)
minStack.push(0)
minStack.push(-3)
print(minStack.getMin())   # return -3
minStack.pop()
print(minStack.top())      # return 0
print(minStack.getMin())   # return -2
minStack.pop()
print(minStack.getMin())   # return -2
minStack.pop()
print(minStack.getMin())   # return -2
minStack.pop()
# print(minStack.getMin())   # return null
        
    

#####################


# class Tests(unittest.TestCase):
  
#     def __init__(self, *args, **kwargs):
#         unittest.TestCase.__init__(self, *args, **kwargs) 





# if __name__ == '__main__':
#   unittest.main()
