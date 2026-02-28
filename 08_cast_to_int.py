x = input ("Type a number: ")
try:
    r=int(x)
    print(type(r))
except Exception as e:
    print(e)