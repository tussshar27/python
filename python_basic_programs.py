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

3. check number is armstrong or not 
eg, 153 = 1³ + 5⁵ + 3³ = 153

a = int(input('Enter the number:'))

def armstrg(a):
    n = a
    i = 0
    while(j>0):
        p = a % 10
        q = p * pow(3)
        i = i + q
        a = a / 10
    return i

print(armstrg(a))

