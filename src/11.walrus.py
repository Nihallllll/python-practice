# Walrus Operator (:=)
# Introduced in Python 3.8
# Allows you to assign AND return a value in a single expression

print("=" * 50)
print("Example 1: Without vs With Walrus Operator")
print("=" * 50)

# WITHOUT WALRUS - Need to write variable twice
numbers = [1, 2, 3, 4, 5]
length = len(numbers)
if length > 3:
    print(f"List is long: {length} items")

# WITH WALRUS - Assign and use in one line
numbers = [1, 2, 3, 4, 5]
if (length := len(numbers)) > 3:
    print(f"List is long: {length} items")

print("\n" + "=" * 50)
print("Example 2: While Loop - Reading User Input")
print("=" * 50)

# WITHOUT WALRUS
# user_input = input("Enter something (type 'quit' to exit): ")
# while user_input != 'quit':
#     print(f"You entered: {user_input}")
#     user_input = input("Enter something (type 'quit' to exit): ")

# WITH WALRUS - Cleaner!
# while (user_input := input("Enter something (type 'quit' to exit): ")) != 'quit':
#     print(f"You entered: {user_input}")

print("\n" + "=" * 50)
print("Example 3: List Comprehension")
print("=" * 50)

# WITHOUT WALRUS - Function called twice
def expensive_computation(x):
    print(f"Computing for {x}...")
    return x * x

numbers = [1, 2, 3, 4, 5]
result = [expensive_computation(n) for n in numbers if expensive_computation(n) > 10]
print(f"Without walrus: {result}")

# WITH WALRUS - Function called only once
result = [value for n in numbers if (value := expensive_computation(n)) > 10]
print(f"With walrus: {result}")

print("\n" + "=" * 50)
print("Example 4: File Processing")
print("=" * 50)

# WITH WALRUS - Process lines while reading
data = ["short", "this is a longer line", "tiny", "another long line here"]

# Filter and process in one go
long_lines = [line for line in data if (line_len := len(line)) > 10]
print(f"Long lines: {long_lines}")
print(f"Last line length was: {line_len}")

print("\n" + "=" * 50)
print("Key Benefits:")
print("=" * 50)
print("1. Less code repetition")
print("2. Better performance (avoid recalculation)")
print("3. More readable in certain scenarios")
print("4. Variable stays in scope after expression")
