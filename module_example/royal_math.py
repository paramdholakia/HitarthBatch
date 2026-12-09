# n = 5 | 5 * 4 * 3 * 2 * 1 = 120
def factorial(n):
    m = 1
    for i in range(1, n + 1):
        m *= i 
    return m 

PI = 3.1415