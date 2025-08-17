# Multiplication Table Generator

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
upto = int(input("Enter the range for multiplication (e.g., 10): "))

for num in range(start, end + 1):
    print(f"\nMultiplication Table for {num}:")
    for i in range(1, upto + 1):
        print(f"{num} x {i} = {num * i}")