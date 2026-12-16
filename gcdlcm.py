def gcd(a, b):
    if(b == 0):
        return a
    else:
        return gcd(b, a % b)
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b)
a = int(input("Enter the first number"))
b = int(input("Enter the second number"))
print(gcd(a, b))
print(lcm(a,b))
    
