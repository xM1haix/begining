a = input('Type "abc": ')
try:
    if a!="abc":
        raise Exception("Is not abc")
except  Exception as e:
    print(f"Exception: {e}")
else:
    print("Else")
finally:
    print("Try finished")