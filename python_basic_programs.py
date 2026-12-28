1. find factorial of a number 

i = int(input('Enter number: '))

def fact(i):
    n = 1
    while(i>0):
        n = i * n
        i = i - 1
    return n

print(fact(i))

2. find simple interest 
p = int(input('Enter principle amount '))
t = int(input('Enter time duration '))
r = int(input('Enter rate of interest '))

def simint(p, t, r):
    n = (p * t * r)/100
    return n

print(f' simple interest: {simint(p, t, r)}')