BASIC PROGRAMS:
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
    while(a>0):
        p = a % 10
        q = p ** 3
        i = i + q
        a = a // 10

    if i == n:
        return f'{n} is an Armstrong number'
    else:
        return f'{n} is not an Armstrong number'

print(armstrg(a))

4. check prime or not
i = int(input('Enter number: '))

def primefunc(i):
    if i <= 1:
        return 'not a prime' 
    flag = 0
    for n in range(2,i):
        if i%n==0:
            flag = 1
            break
    if flag == 1:
        return 'not a prime'
    else:
        return 'prime'

print(primefunc(i))

5. Nth Fibonacci series
i = int(input('Enter number: '))

def fibo(i):
    a = 0
    b = 1
    l = []
    while i>0:
        l.append(a)
        m = a + b
        a = b
        b = m
        i = i - 1
       
    return l

print(fibo(i))




ARRAY/LIST:
1. Find max value from a list
l1 = [10,20,30,40,50]

m = max(l1)
print(m)

l1.sort()
print(l1[-1])

n = l1[0]     #if we give n = 0 then it will not consider negative number from a list as max will be 0 for negative 
for i in range(0, len(l1)):
    if l1[i] > n:
        n = l1[i]

print(n)

2. Split and rotate an array
arr = [1,2,3,4,5]
n = int(input('enter number: '))

arr[:] = arr[n:] + arr[:n]

print(arr)

3. Find remainder of an array multiplication divided by N

der arrmul():
    arr = [10,20,30,40]
    n = 2
    m = 1

    for i in arr:
        m = i * m
    a = m % n
    return a

print(arrmul())

4. check if the given array us monotonic.
arr = [2, 4, 7, 9]
arr2 = sorted(arr)
arr3 = sorted(arr,reverse=True)

if arr == arr2 or arr == arr3:
    print('monotonic')
else:
    print('non monotonic')

inc = True
dec = True
for i in range(len(arr)-1):
    if arr[i] > arr[i+1]:
        inc = False
    if arr[i] < arr[i+1]:
        dec = False
if inc or dec:
    print('monotonic')
else:
    print('non monotonic')




