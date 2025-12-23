cities = ["Pune","Mumbai","Ahmedabad","Banglore","Delhi"]
print("Third City is: ",cities[2], "and The last City is: ",cities[-1])

oddNum = []
for i in range(10):
    number = int(input("Enter the Numbers: "))
    if number % 2 != 0:
        oddNum.append(number)
    else:
        print("That's not an odd number! Try again.")
        number = int(input(f"Re-enter odd number {i+1}: "))
        oddNum.append(number)
print("List of odd Numbers: ",oddNum)

nums = [2, 4, 6, 8, 10]
print(nums[-2])

a = [1,2,3]
b = [4,5,6]
print(a + b)

l1 = [1, [2,3,[4,5]], 6]
print(l1[1][2][1])

colors = ["red","blue","green","yellow","black","white"]
print(colors[2:4])
print(colors[-2:])

even = [2,4,6,8,10,12,14,16,18,20,22,24,26,28,30]
print(even[3:8])

list1 = [11,22,33,44,55,66,77]
print(list1[::-1])

nums = [100,200,300,400,500,600]
print(nums[2:5])

x = [1,2,3,4,5,6,7,8,9]
print(x[0:len(x):2])

marks = [45, 56, 78, 89, 90]
marks.insert(1, 60)
marks.append(95)
print(marks)

l = [10,20,30,40,50]
l.remove(20)
l.insert(1, 25)
l.remove(30)
l.insert(2, 35)
l.remove(40)
l.insert(3, 45)
print(l)

names = ["sid","Laksh","Amit"]
names.append("Priti")
names.append("Chhaya")
names.append("Anonomus")
print(names)

l11 = [11,22,33,44]
l22 = [12,13,14]
l11.extend(l22)
print(l11)

l12 = ["Java","C++","C","Go"]
l12.insert(1, "Python")
print(l12)

lis = [100,200,300,400,500,600]
lis.remove(500)
print(lis)

list2 = [10,20,30,40,50]
list2.pop()
print(list2)

letters = ['d','a','z','c','b']
letters.sort()
print(letters)
letters.sort(reverse=True)
print(letters)

num1 = [12,45,34,22,76,67]
num2 = sum(num1)
num3 = max(num1)
num4 = min(num1)
print("Sum is ",num2)
print("Maximum no. is ",num3)
print("Minimum no. is ",num4)