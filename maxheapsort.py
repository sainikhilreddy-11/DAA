class MaxHeap:
    def __init__(self):
        self.heap = []

    def _parent(self, i): return (i - 1) // 2
    def _left_child(self, i): return 2 * i + 1
    def _right_child(self, i): return 2 * i + 2

    def push(self, val):
        """Insert a value and sift it up to maintain max heap property."""
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        """Extract and return the maximum value (root)."""
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        root_val = self.heap[0]
        # Move last element to root and sift down
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root_val

    def peek(self):
        """Get max element without removing it."""
        return self.heap[0] if self.heap else None

    def _sift_up(self, i):
        while i > 0 and self.heap[i] > self.heap[self._parent(i)]:
            p = self._parent(i)
            self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
            i = p

    def _sift_down(self, i):
        n = len(self.heap)
        max_idx = i

        left = self._left_child(i)
        right = self._right_child(i)

        if left < n and self.heap[left] > self.heap[max_idx]:
            max_idx = left
        if right < n and self.heap[right] > self.heap[max_idx]:
            max_idx = right

        if i != max_idx:
            self.heap[i], self.heap[max_idx] = self.heap[max_idx], self.heap[i]
            self._sift_down(max_idx)

# Example Usage
max_heap = MaxHeap()
for num in [10, 30, 20, 50, 15]:
    max_heap.push(num)

print("Heap Array:", max_heap.heap)   # Output: [50, 30, 20, 10, 15]
print("Extract Max:", max_heap.pop())  # Output: 50
print("New Root:", max_heap.peek())    # Output: 30