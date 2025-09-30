a = int(input("Enter 1st num : "))
b = int(input("Enter 2nd num : "))
c = int(input("Enter 3rd num : "))

if a > b and a > c:
    print("Largest number:", a)
elif b > a and b > c:
    print("Largest number:", b)
else:
    print("Largest number:", c)
