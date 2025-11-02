n = int(input('Enter number of terms: '))
a = 0
b = 1
count = 0
print('Fibonacci sequence: ')
while count < n:
    print(a)
    c = a + b
    a = b
    b = c
    count += 1
