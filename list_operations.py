numbers = [12, 5, 8, 20, 3]

print("Original:", numbers)
print("Ascending:", sorted(numbers))
print("Descending:", sorted(numbers, reverse=True))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))

numbers.append(15)
print("After append:", numbers)
