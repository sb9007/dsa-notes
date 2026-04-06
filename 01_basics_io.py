# ============================================================
# DSA Notes - Python Basics: Input / Output
# Source: TakeUForward - C++ Basic I/O (Python equivalent)
# ============================================================

# --- 1. Imports (no import needed for basic I/O) ---
import math
print(math.sqrt(16))  # 4.0

# --- 2. Output ---
print("Hey, Striver!")

# --- 3. Multiple lines ---
print("Line 1") # By default each print() function call adds a newline at the end i.e. consecutive print() statements appear on seperate lines automatically.a
print("Line 2")

# Same line (override default newline):
print("Hey,", end=" ") # This is to prevent print() function to add a newline at the end, hence prints on the same line i.e. Hey, Striver! after this the newline would be added at the end due to the second function.
print("Striver!")

# --- 4. \n and flush ---
print("Hey, Striver!\nSecond line")
print("Flushed output", flush=True)  # like std::endl

# --- 5. Input ---
x = int(input("Enter a number: "))
print("Value of x:", x)

# --- 6. Multiple inputs ---
x, y = map(int, input("Enter two numbers: ").split())
print("Value of x:", x, "and y:", y)



