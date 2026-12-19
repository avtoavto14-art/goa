# Compare if a is greater than b and store the result in result.

#task 8 
def is_even(a, b):
    result=True
    if a>b:
        result=True
    elif a<b:
        result=False
    return result
print(is_even(2, 3))