class MinStack:

    def __init__(self):
        self.minstack=[]
        self.stack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack==[]:
            self.minstack.append(val)
        else:
            self.minstack.append(min(self.minstack[-1],val))
            


    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        num=self.stack[-1]
        return num

    def getMin(self) -> int:
        return self.minstack[-1]
