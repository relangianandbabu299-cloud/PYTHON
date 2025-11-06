def fibonacci(n):
    if n<= 0:
        return ("ENter the number that is valid (1-infinate)")
    elif n==1:
        return 0
    elif n==2:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

n = int(input("eneter the position of fibonacci number to find:"))
print(f"the {n}the FIbb is :{fibonacci(n)}")
