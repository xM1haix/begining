def takeIntAsInput( a):
    while True:
        try:
            return int(input(f"Insert {a} number: "))
        except:
            print("Something went wron try again")
a =takeIntAsInput("first")
b =takeIntAsInput("second")
if a==b:
    print("Number are eqauls")
elif a>b:
    print("first number is greater then second number")
else:
    print("first number is smaller then second number")