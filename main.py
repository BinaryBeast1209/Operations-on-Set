values = {1, 2, 2, 3, 4, 4, 4}
print("Set :", values)

values.update([5])
print("Updated Set:", values)

first = values
second = {2, 4, 6}

print("\nFirst Set:", first)
print("Second Set:", second)

print("Difference Result:")
print(first - second)

print("Symmetric Difference Result:")
print(first ^ second)
