class MinStack:

    def __init__(self):
        self.stack = collections.deque([])
        self.heap = []
        self.table = defaultdict(int)

    def push(self, val: int) -> None:
        self.stack.append(val)
        heapq.heappush(self.heap, val)

    def pop(self) -> None:
        val = self.stack.pop()
        self.table[val] += 1
        return val

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        while self.table[self.heap[0]]:
            self.table[self.heap[0]] -= 1
            heapq.heappop(self.heap)
        return self.heap[0]
