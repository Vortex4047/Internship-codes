count = int(input("How many numbers do you want to check? "))

for _ in range(count):
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")