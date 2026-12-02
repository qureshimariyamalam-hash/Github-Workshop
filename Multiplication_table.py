
print("===== MULTIPLICATION TABLE GENERATOR =====")

try:
    number = int(input("Enter a number: "))

    print(f"\nMultiplication table of {number}")

    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")

except ValueError:
    print("Please enter a valid whole number.")
