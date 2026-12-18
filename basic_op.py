def basic_op(operator, value1,value2):
    if operator=='+':
        result=value1+value2
    elif operator=='-':
        result=value1-value2
    elif operator=='*':
        result=value1*value2
    elif operator=='/':
        result=int(value1/value2)
        
    return result

print(basic_op('+', 4, 7))
print(basic_op('-', 15, 18))
print(basic_op('*', 5, 5))
print(basic_op('/', 49, 7))