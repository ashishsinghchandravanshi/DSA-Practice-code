class StackOverflowError(Exception):
    pass

class StackUnderflowError(Exception):
    pass


class Stack:
    def __init__(self, max_size=None):
        self.stack = []
        self.max_size = max_size


    # UPDATED PUSH → multiple elements support
    def push(self, *elements):
        for element in elements:
            if self.max_size is not None and len(self.stack) >= self.max_size:
                raise StackOverflowError("Stack overflow reached")
            self.stack.append(element)
            print(f"{element} pushed into stack")


    def pop(self):
        if self.isEmpty():
            raise StackUnderflowError("Stack underflow reached")
        return self.stack.pop()


    # FIXED PEEK
    def peek(self):
        if self.isEmpty():
            raise StackUnderflowError("Stack underflow reached")
        return self.stack[-1]


    def isEmpty(self):
        return len(self.stack) == 0


    def display(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Stack elements:", self.stack)





size = input("Enter max size of stack (press Enter for unlimited): ").strip()
size = int(size) if size else None

s = Stack(size)


while True:
    print("\n---- STACK MENU ----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            vals = input("Enter element(s) separated by space: ").split()
            s.push(*vals)   # multiple push support


        elif choice == "2":
            print("Popped:", s.pop())


        elif choice == "3":
            print("Top element:", s.peek())


        elif choice == "4":
            s.display()


        elif choice == "5":
            print("Exiting program.")
            break


        else:
            print("Invalid choice!")


    except (StackOverflowError, StackUnderflowError) as e:
        print("Error:", e)