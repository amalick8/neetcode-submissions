class Deque:
    
    def __init__(self):
        self.items = []

    def isEmpty(self) -> bool:
        return len(self.items) == 0 

    def append(self, value: int) -> None:
        self.items.append(value)

    def appendleft(self, value: int) -> None:
        self.items.insert(0, value)

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        return self.items.pop()

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        return self.items.pop(0)
        
