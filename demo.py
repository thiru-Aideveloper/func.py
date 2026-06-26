'''def add(x, y):
    a = x
    b = y
    c = a + b
    print("Add value :", c)

def concat(fn="praveen",ln="kumar"):
    print(f"Full Name :{fn} {ln}")

add(4,5)
concat()
concat("ramesh")
concat("Ramesh","babu")

'''
'''
#task1
def series1():
    for i in range(2,17,2):
        print(i)

series1()

def series2():
    for i in range(50,-1,-10):
        print(i)

series2()

#task2
def square(a):
    print(a**2)

square(5)
#task3
def cube(b):
    print(b**3)

cube(5)

#task4
def split_a(n):
    for digit in str(n)[::-1]:
        print(digit,end='')
    print()

split_a(4327)
'''
#task5
def armstrong(n):
    n = int(n)
    s=0
    while n>0:
        digit=n%10
        s=s*10+digit
        n=n//10
    print(digit,end='')
    print(s,end='')
armstrong(153)
