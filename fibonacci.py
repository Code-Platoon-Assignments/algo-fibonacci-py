"""Module for returning the fibonacci of number"""
def fibonacci(n):
    """Function to return the fibonacci of n"""
    fib_list =[0,1]
    if n in fib_list:
        return n
    
    total = 0

    for __ in range(2,n+1):
        # used __ because it doesn't need to be accessed
        total = sum(fib_list)
        fib_list[0] = fib_list[1]
        fib_list[1]= total
    return total

