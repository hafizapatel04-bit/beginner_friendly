import time
import random
import os

# Clear the terminal for better output
os.system('cls' if os.name == 'nt' else 'clear')

# Fancy intro
print("🔢 Python Array Demonstration")
print("-" * 40)
time.sleep(0.8)

# Step 1: Create an array (list in Python)
numbers = [10, 20, 30, 40, 50]
print(f"Step 1️⃣  Created an array: {numbers}")
time.sleep(1)

# Step 2: Accessing elements
print("\nStep 2️⃣  Accessing array elements:")
print(f"   First element: {numbers[0]}")
print(f"   Last element: {numbers[-1]}")
time.sleep(1)

# Step 3: Adding elements
print("\nStep 3️⃣  Adding elements to the array:")
numbers.append(60)
print(f"   Added 60 → {numbers}")
numbers.insert(2, 25)
print(f"   Inserted 25 at position 2 → {numbers}")
time.sleep(1)

# Step 4: Removing elements
print("\nStep 4️⃣  Removing elements:")
removed = numbers.pop()
print(f"   Removed last element ({removed}) → {numbers}")
numbers.remove(25)
print(f"   Removed 25 by value → {numbers}")
time.sleep(1)

# Step 5: Loop through the array
print("\nStep 5️⃣  Looping through array values:")
for i, val in enumerate(numbers):
    time.sleep(0.3)
    print(f"   Index {i} → Value {val}")
time.sleep(1)

# Step 6: Searching for an element
print("\nStep 6️⃣  Searching for elements:")
if 30 in numbers:
    print("   30 is present in the array ✅")
else:
    print("   30 not found ❌")
time.sleep(1)

# Step 7: Sorting the array
print("\nStep 7️⃣  Sorting the array:")
numbers.extend(random.sample(range(5, 100, 5), 5))
print(f"   Extended array → {numbers}")
numbers.sort()
print(f"   Sorted array → {numbers}")
time.sleep(1)

# Step 8: Reverse the array
print("\nStep 8️⃣  Reversing the array:")
numbers.reverse()
print(f"   Reversed array → {numbers}")
time.sleep(1)

# Step 9: Using list comprehensions
print("\nStep 9️⃣  Squaring all numbers using list comprehension:")
squares = [n ** 2 for n in numbers]
print(f"   Squares → {squares}")
time.sleep(1)

# Step 10: Final summary
print("\n🎉 Final Array Summary 🎉")
print(f"   Original array: {numbers}")
print(f"   Array length: {len(numbers)}")
print(f"   Maximum value: {max(numbers)}")
print(f"   Minimum value: {min(numbers)}")
print("\n✅ Array operations completed successfully!\n")
