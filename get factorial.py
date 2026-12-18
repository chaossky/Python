# get factorial
def factorial(n):
    value=1
    if n>0 or n<13:
        for i in range(1,n+1):
            value=value*i
        return value
    elif n==0:
        return value
    else:
        return -1

print(factorial(0))
print(factorial(1))
print(factorial(2))
print(factorial(3))
print(factorial(4))
print(factorial(5))
print(factorial(-1))
