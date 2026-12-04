class MinStack:

    def __init__(self):
        self.stacky = []
        return None

    def push(self, val: int) -> None:
        self.stacky.append(val)
        return None

    def pop(self) -> None:
        self.stacky.pop()
        return None

    def top(self) -> int:
        return self.stacky[-1]

    def getMin(self) -> int:
        return min(self.stacky)
