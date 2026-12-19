# Check if a number a is greater than 0. Store True in result if it is, otherwise store False.

#task 11
def number(a):
    result=True
    if a>0:
        result=True
    elif a<0:
        result=False
    return result
print(number(-2)) 