numbers = []
count = int(input("How many numbers do you want to enter? "))

for i in range(count):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

even_numbers = []
odd_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)
    else:
        odd_numbers.append(number)
unique_numbers = set(numbers)

print("\n--- Number Analysis ---")
print("All Numbers:", numbers)
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)
print("Unique Numbers:", unique_numbers)
print("Largest Number:", max(numbers))
print("Smallest Number:", min(numbers))
print("Total:", sum(numbers))
