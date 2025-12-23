s = "sidhharthsolanki"
reversed_s =" "
for i in range(len(s) - 1, -1, -1):
    reversed_s += s[i]
print(f"Original: {s}")
print(f"Reversed: {reversed_s}")
    
n1 = 0
n2 = 1
n = int(input("Enter the number of terms: "))
print(n1)
print(n2)
for i in range(n1,n):
    n3 = n1 + n2
    n1 = n2
    n2 = n3
    print(n3,end=" ")
    
data = {"name": "Alice", "age": 25, "city": "Pune"}     
for i in data:
    print(i)
    
d1= {"name": "Alice", "age": 25, "city": "Pune"}
for i in d1:
    print(d1[i])
    
d2 = {"name": "Alice", "age": 25, "city": "Pune"}    
for i in d2:
    print(d2)
    
d3 = {"name": "Alice", "age": 25, "city": "Pune"}
for i in d3:
    print(len(d3))
c = len(d3)
print(c)    

sum1 = 0
d4 = {"a": 10, "b": 20, "c": 30}
for i in d4:
    sum1 = sum1 + d4[i]
print(sum1)    

students = {"Aarav": 35,"Priya": 55,"Rohan": 42,"Meera": 28,"Ishita": 75}
for i in students:
    if students[i] >= 40:
        print(i,students[i])

i = 1
n = 7
prod = 1
while i <= 10:
    prod = prod * i
    print(f"{n} x {i} = {n*i}")
    i += 1
    
i = 1    
n = 100
sum2 = 0    
while i <= n:
    if i % 2 == 0:
        sum2 = sum2 + i
    i += 1
print(sum2)    
 
i = 1    
n = 100
sum3 = 0    
while i <= n:
    if i % 2 == 1:
        sum3 = sum3 + i
    i += 1
print(sum3)    

i = 1
c = 0
d = int(input("Enter the Digit: "))
while d != 0:
    rem =  d % 10
    c += 1
    d //= 10
    i += 1
print(c)    
    
s = 'python'
i = len(s)
rev = ""  
while i >= 0:
    rem = s % 10
    rev = rev + rem
    i += 1
print(rev)    
