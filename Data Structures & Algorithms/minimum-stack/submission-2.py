class MinStack:

    def __init__(self):
        self.minStack = []
        self.curMin = float('inf')


    def push(self, val: int) -> None:
        self.curMin = min(self.curMin, val)
        self.minStack.append((val, self.curMin))

    def pop(self) -> None:
        self.minStack.pop()
        if self.minStack:
            self.curMin = (self.minStack[-1])[1]
        else:
            self.curMin = float('inf')

    def top(self) -> int:
        return (self.minStack[-1])[0]

    def getMin(self) -> int:
        return (self.minStack[-1])[1]
        
