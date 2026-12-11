class MinStack(object):

    def __init__(self):
        self.stack = []
        self.trackStack = []

    def push(self, value):
        self.stack.append(value)
        if len(self.trackStack) == 0 :
            self.trackStack.append(value)
        else :
            self.trackStack.append(min(value, self.trackStack[-1]))


    def pop(self):
        self.stack.pop()
        self.trackStack.pop()
        

    def top(self):
        return self.stack[-1]
        

    def getMin(self):
        return self.trackStack[-1]


    def __str__(self) :
        return str(self.stack)

s = MinStack()
s.push(-2)
s.push(0)
s.push(-3)
y = s.getMin()
x = s.top()
print(s, x, y)