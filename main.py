def factorial(a):
    if a==0 or a==1:
        return 1
    else:
        return a*factorial(a-1)
print("factorial of 0:", factorial(0))
print("factorial of 1:", factorial(1))
print("factorial of 2:", factorial(2))
print("factorial of 5:", factorial(5))
print("factorial of 10:", factorial(10))