# BankAccount with encapsulation
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        print(f"Deposited ₹{amount}. Balance: ₹{self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
        print(f"Withdrew ₹{amount}. Balance: ₹{self.__balance}")

    def get_balance(self):
        return self.__balance

    def __repr__(self):
        return f"BankAccount(owner={self.owner}, balance=₹{self.__balance})"

acc = BankAccount("Ravi", 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc)

# Stack using OOP
class Stack:
    def __init__(self): self._data = []
    def push(self, item): self._data.append(item)
    def pop(self):
        if self.is_empty(): raise IndexError("Stack is empty")
        return self._data.pop()
    def peek(self):
        if self.is_empty(): raise IndexError("Stack is empty")
        return self._data[-1]
    def is_empty(self): return len(self._data) == 0
    def __len__(self): return len(self._data)
    def __repr__(self): return f"Stack({self._data})"

s = Stack()
for v in [10, 20, 30]: s.push(v)
print(f"Peek: {s.peek()}, Pop: {s.pop()}, Stack: {s}")
