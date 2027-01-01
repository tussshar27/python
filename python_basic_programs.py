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
IMPORTANT: / returns float whereas // returns int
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
-----
l1.sort()
print(l1[-1])
-----
n = l1[0]     #if we give n = 0 then it will not consider a negative number from a list as max will be 0 for negative 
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
-----
if arr == arr2 or arr == arr3:
    print('monotonic')
else:
    print('non monotonic')
-----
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

5. Program to interchange the first and last elements in a list
l1 = [10, 20, 30, 40, 50]

def interchange(l1):
    f = l1[0]
    l = l1[-1]
    l1[0] = l
    l1[-1] = f
    return l1

print(interchange(l1))
-----
l1[0], l1[-1] = l1[-1], l1[0]

6. Find length of a list
l1 = [1,2,3,4,5]
print(len(l1))
-----
c = 0
for i in l1:
    c = c + 1
print(c)

7. check if elements exists in list

    def existsfunc():
        l1 = [10,20,30,40,50]
        n = 40
        for i in l1:
            if i == n:
                return f'{n} exists in a list'
        return f'{n} does not exists in a list'
-----
if n in l1:
    print('Element exists in a list')
else:
    print('Element does not exists in a list')

8. clear a list
l1 = [10,20,30,40]
l1.clear()
print(l1)

9. reversing a list
l1 = [10,20,30,40,50]
print(l1[::-1]
-----
l1.reverse()
print(l1)

10. find sum of all elements in a list
l1 = [10,20,30,40]
n = 0
for i in l1:
    n = n + i
print(n)
-----
lc = sum([i for i in l1]) 
print(lc)

11. multiply all elements in a list
l1 = [2,4,5]
m = 1
for i in l1:
    m = m * i
print(m)

12. find smallest number in a list
l1 = [6,10,4,9,5,2]
l1.sort()
print(l1[0])
-----
print(min(l1))

13. find second largest number in a list
l1 = [6,10,4,9,5,2]
l1.sort()
print(l1[-2])
-----
l1.sort(reverse=True)
print(l1[1])

14. program to find N largest elements from a list
l1 = [23,46,76,53,20]
n = 2

def nlargest(l1,n):
    l1.sort(reverse=True)
    return l1[:n]

print(nlargest(l1,n))
-----
l1.sort()
print(l1[-n:])

15. print all even numbers in a range
s = 1
e = 10
l = []
for i in range(1,e+1):
    if i%2 == 0:
        l.append(i)
return l
-----
res = [i for i in range(1,e+1) if i%2==0]
print(res)

16. print all odd numbers in a range
s = 1
e = 10
l = []
for i in range(1,e+1):
    if i%2 != 0:
        l.append(i)
return l
-----
res = [i for i in range(1,e+1) if i%2!=0]
print(res)

17. print positive numbers in a list
a = [-2, 10, 5, -43, 78]
def positive(a):
    for i in a:
        if i > 0:
            print(i)
    return
positive(a)
-----
def positive2(a):
    b = [i for i in a if i > 0]
    return b

18. remove multiple elements from a list
IMPORTANT: pop() removes an element using its index, whereas remove() removes an element using its value.
l1 = [10, 20, 30, 40, 50, 60]
r = [30, 50, 10]
def remove(l1, r):
    for i in r:
        if i in l1:
            l1.remove(i)
    return l1

remove(l1, r)
-----
def remove2(l1, r):
    l2 = []
    for i in l1:
        if i not in r:
            l2.append(i)
    return l2

remove2(l1, r)
-----
def removelist(l1, r):
    l2 = [i for i in l1 if i not in r]
    return l2

removelist(l1, r)

19. remove empty list from a list
a = [[1,2], [], [3,4], [], [5]]

def emptylist(a):
    b = [i for i in a if i]
    return b

print(emptylist(a))
-----
m = []
for i in a:
    if i:
        m.append(i)
        
20. cloning a list
l1 = [1,2,3,4]
l2 = l1.copy()
print(l2)
-----
l2 = l1[:]
print(l2)
-----
a = [i for i in l1]
print(a)

21. print duplicates from a list of integer
l1 = [1,1,2,4,5,6,5,7]
for i in range(0, len(l1)):
    for j in range(i+1, len(l1)):
        if l1[i] == l1[j]:
            print(l1[i])
-----
l2 = l1.set()
print(l2)

22. print cumulative sum (running sum) af a list
l1 = [1,2,3,4]

def cumulative(l1):
    l2 = []
    n = 0
    for i in l1:
        n = i + n
        l2.append(n)
    return l2
print(cumulative(l1))
-----
l2 = [sum(l1[:i+1]) for i in range(len(l1))]
print(l2)

23. sum of number digits in a list
IMPORTANT: / returns float whereas // returns int
l1 = [123, 456, 789]
n = 0
for i in l1:
    b = i
    while(b>0):
        a = b % 10
        n = n + a
        b = b // 10
print(n)




STRING:
1. program to check if string is palindrome or not.
IMPORTANT: reverse() does not work with string, its a list method.
str = 'madam'
str2 = str[::-1]
if str == str2:
    print('palindrome')
else:
    print('not palindrome')

2. reverse words in a given string.
str = 'python is fun'
words = str.split(' ')
print(words)

rwords = words[::-1]
print(rwords)

str2 = ' '.join(rwords)
print(str2)

3. remove letter from a string.
str = 'hello world'
r = 'l'
def rletter(str,r):
    str2 = str.replace(r, '')
    return str2

print(rletter(str,r))
-----
str = 'hello world'
r = 'l'
str2 = ''.join([s for s in str if s != r])

4. check if a substring is present in a given string.
s1 = 'geekforgeeks'
s2 = 'for'
if s2 in s1:
    print('substring is present')
else:
    print('substring is not present')

5. find words frequency.
s1 = 'hello world hello everyone'
w = s1.split(' ')
print(w)
dic = {}
for d in w:
    if d in dic:
        dic[d] = dic[d] + 1
    else:
        dic[d] = 1
print(dic)

6. convert snake case to pascal case
input: geeksforgeeks_is_best
output: GeeksforgeeksIsBest

s1 = 'geeksforgeeks_is_best'
l1 = s1.split('_')            #list is created
s2 = ''.join([i.title() for i in l1])
print(s2)

7. find length of a string
s1 = 'hello world'
print(len(s1))
-----
l = 0
for i in s1:
    l = l + 1
print(l)

8. program to print even length words.
s1 = 'This is a python language'
l1 = s1.split(' ')        #list is created
l2 = []
for i in l1:
    if len(i) % 2 == 0:
        l2.append(i)
s2 = ' '.join(l2)
print(s2)

9. program to check string contains all vowels.
s1 = 'education'
l1 = ['a', 'e', 'i', 'o', 'u'] #OR l1 = 'aeiou' , below code will work same for string as well
flag = 0
for i in l1:
    if i not in s1:
        flag = 1

if flag == 1:
    print('string does not contains all the vowels')
else:
    print('string contains all the vowels')

10. program to count the matching characters.
s1 = 'apple'
s2 = 'grape'
c = 0
s3 = set(s1)            # considering only unique values
for i in s3:
    if i in s2:
        c = c + 1
print(c)

11. program to remove all the duplicates from a string.
s1 = 'geeksforgeeks'
s2 = set(s1)
print(s2)
s3 = ''.join(s2)
print(s3)

12. program to find least frequent character in a string.
s1 = 'GeeksforGeeks'
d1 = {}
for i in s1:
    if i in d1:
        d1[i] = d1[i] + 1
    else:
        d1[i] = 1
min = min(d1.values())
for i in d1:
    if d1[i] == min:
        print(d1[i],i)
# Output:
# 1 f
# 1 o
# 1 r

d1 = {'a': 2, 'b': 3, 'c': 5}
print(d1['b'])
# Output: 3

13. program to find max frequent character in a string.
#IMPORTANT QUESTION:
s1 = 'GeeksforGeeks'
d1 = {}
for i in s1:
    if i in d1:
        d1[i] = d1[i] + 1
    else:
        d1[i] = 1
m = max(d1.values())
for i in d1:
    if d1[i] == m:
        print(d1[i],i)

14. program to split and join a string.
s1 = 'hello, how are you?'
l1 = s1.split(' ')
s2 = '-'.join(l1)
print(s2)
# Output: hello,-how-are-you?

15. program to check if the given string is binary or not.
s1 = '101011100010'
flag = 0
for i in s1:
    if i not in ('0','1'):
        flag = 1
if flag == 0:
    print('string is binary')
else:
    print('string is not bianry')

16. program to find uncommon words from two strings.
a = "Geeks for Geeks"
b = "Learning from Geeks for Geeks"
l1 = a.split(' ')
l2 = b.split(' ')
l3 = []
for i in l2:
    if i not in l1:
        l3.append(i)

for j in l1:
    if j not in l2:
        l3.append(j)
        
s2 = ' '.join(l3)
print(s2)
# Output: Learning from

17. program to replace duplicate words in a string.
#TOUGH QUESTION:
    #there are three checks:
    #1. check in main string
    #2. check in supporting dictionary
    #3. check in created set
s1 = 'Gfg is best . Gfg also has Classes now. Classes help understand better .'
l1 = s1.split(' ')
d = {'Gfg': 'It', 'Classes': 'They'}
s = set()
for i, word in enumerate(l1):
    if word in d:
        if word in s:
            l1[i] = d[word]
        else:
            s.add(word)
s2 = ' '.join(l1)
print(s2)
# Output:
# Gfg is best . It also has Classes now. They help understand better.


















