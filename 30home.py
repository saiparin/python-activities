
n = int(input("Enter a number: "))
odds = [i for i in range(1, n) if i % 2 != 0]
print(f"Odd numbers: {odds}")

fruits = ["apple", "banana", "cherry"]
capitalized_fruits = [f.capitalize() for f in fruits]
print(f"Capitalized: {capitalized_fruits}")