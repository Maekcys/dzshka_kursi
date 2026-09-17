class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        return self._items.pop(0) if not self.is_empty() else None

    def peek(self):
        return self._items[0] if not self.is_empty() else None

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Magazin:
    def __init__(self):
        self.queue = Queue()

    def dobavit(self, name):
        self.queue.enqueue(name)

    def obsluzhit(self):
        return self.queue.dequeue()

    def kashir_videt(self):
        return self.queue.peek()


magazin = Magazin()
magazin.dobavit("Алексей")
magazin.dobavit("Мария")
magazin.dobavit("Иван")

print("Первый в очереди:", magazin.kashir_videt())  
print("Обслужен:", magazin.obsluzhit())             
print("Следующий в очереди:", magazin.kashir_videt()) 


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop() if not self.is_empty() else None

    def peek(self):
        return self._items[-1] if not self.is_empty() else None

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


def is_valid_brackets(s: str) -> bool:
    stack = Stack()
    brackets_map = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in brackets_map.values():
            stack.push(char)
        elif char in brackets_map:
            if stack.is_empty() or stack.pop() != brackets_map[char]:
                return False

    return stack.is_empty()


test_cases = ["({[]})", "()[]{}", "(]", "([)]", "(((", "a + {b * (c + d)}"]

for test in test_cases:
    print(f"'{test}': {is_valid_brackets(test)}")