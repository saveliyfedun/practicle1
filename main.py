from collections import deque


class Stack:

  def __init__(self):
    self._items = []

  def push(self, item):
    self._items.append(item)

  def pop(self):
    if self.is_empty():
      raise IndexError("Pop from empty stack")
    return self._items.pop()

  def peek(self):
    if self.is_empty():
      raise IndexError("Peek from empty stack")
    return self._items[-1]

  def is_empty(self) -> bool:
    return len(self._items) == 0

  def __len__(self) -> int:
    return len(self._items)


class Queue:

  def __init__(self):
    self._items = deque()

  def enqueue(self, item):
    self._items.append(item)

  def dequeue(self):
    if self.is_empty():
      raise IndexError("Dequeue from empty queue")
    return self._items.popleft()

  def front(self):
    if self.is_empty():
      raise IndexError("Front from empty queue")
    return self._items[0]

  def is_empty(self) -> bool:
    return len(self._items) == 0

  def __len__(self) -> int:
    return len(self._items)


# Приклад використання:
s = Stack()
s.push(10)
s.push(20)
print("Stack pop:", s.pop())  # 20

q = Queue()
q.enqueue("A")
q.enqueue("B")
print("Queue dequeue:", q.dequeue())  # A