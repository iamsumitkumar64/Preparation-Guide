# Global variable
x = "Global variable"  # Global scope

# Function demonstrating Local Scope
def global_scope_example():
    x = "Local variable"  # Local scope
    print(f"Inside the function (Local Scope): {x}")

# Function demonstrating Enclosing Scope
def enclosing_scope_example():
    x = "Enclosing variable"  # Enclosing scope

    def inner():
        print(f"Inside the inner function (Enclosing Scope): {x}")
    
    inner()

# Function demonstrating Namespace: Using different namespaces
def demonstrate_namespace():
    # Local namespace
    y = "Local in function"
    print(f"Inside the function, Local Namespace: {y}")
    
    # Global namespace
    print(f"Accessing Global Namespace: {x}")

# Function that demonstrates the use of 'self'
class Person:
    def __init__(self, name):
        self.name = name  # Instance variable

    def greet(self):
        print(f"Hello, my name is {self.name}")  # Accessing instance variable with 'self'

# Function demonstrating a return statement
def add(a, b):
    return a + b

# Main function
def main():
    # Demonstrating variable scopes
    print(f"Global scope (outside functions): {x}")
    global_scope_example()

    # Enclosing scope example
    enclosing_scope_example()

    # Demonstrating the use of namespaces
    demonstrate_namespace()

    # Demonstrating the use of a class and self
    person = Person("Alice")
    person.greet()

    # Demonstrating return statement
    result = add(5, 3)
    print(f"Sum of 5 and 3 is: {result}")

# Check if the script is run directly
if __name__ == "__main__":
    main()
print(globals().keys())