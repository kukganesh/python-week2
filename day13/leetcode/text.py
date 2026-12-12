'''class MinStack(object):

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

def findAnagrams(s, p):
    win = len(p)
    num = {}
    target = 0
    count = 0
    index = []
    left = 0
    for i in range(win) :
        if p[i] not in num :
            num[p[i]] = i
        target += num[p[i]]
    print("nums",num)
    print("target", target)
    for ch in s[:win] :
        if ch in p :
            count += num[ch]
        else :
            count += 10000
        
    if count == target :
        index.append(0)
    print(index)
    for right in range(win,len(s)) :
        if s[left] in p :
            count -= num[s[left]]
        else :
            count -= 10000
        left += 1
        if s[right] in p :
            count += num[s[right]]
        else :
            count += 10000
        if count == target :
            index.append(left)
    return index

s = "baa"
p = "aa"
'''
def findAnagrams(s, p):
    target = {}
    current = {}
    index = []
    win = len(p)
    for ch in p :
        if ch in target :
            target[ch] += 1
        else :
            target[ch] = 1
            current[ch] = 0
    for ch in s[:win] :
        if ch in current :
            current[ch] += 1

    if current == target :
        index.append(0)
    left = 0
    for right in range(win,len(s)) :
        if s[left] in current :
            current[s[left]] -= 1
        left += 1
        if s[right] in current :
            current[s[right]] += 1
        if current == target :
            index.append(left)
    return index
 
s = "cccccccbbbbbbbbbaaaaa"
p = "abc"
x = findAnagrams(s,p)
print(x)
