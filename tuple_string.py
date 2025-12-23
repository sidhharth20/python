tp = (12,13,45,67,98,33)
l = len(tp)
print(l)

tp1 = ["sid","Laksh","Amit","Priti","Chhaya"]
print(tp1[-2])

tp2 = (10,20,30,40,50)
print(tp2[1:4])

tp3 = ("a", "b", "c")
tp4 = ("d","e")
print(tp3 + tp4)
    
tp5 = (1,2,3,4,5)
print(tp5[-3:])

nt = (1, (2,3), (4,5,6))
print(nt[2][1])

a = 10
b = 20
a, b = b, a
print("After swapping:")
print("a =", a)
print("b =", b)

tpd = (5,5,5,10,20)
c = tpd.count(5)
print(c)

tp6 = (2,4,6,8,10)
print(tp6.index(8))

person = ("ram", 25, "pune")
print(person)

person1 = ("ram", 25, "pune")
name, age, city = person1
print("Name:", name)
print("Age:", age)
print("City:", city)

t1 = (1,2,3,4,5,6,7,8,9,10)
print(t1[0:len(t1):2])

t2 = (1,2,3,4,5)
print(t2[::-1])

s = "Python Programming"
print(s[0])
print(s[-1])

s1 = "HelloWorld"
print(s1[0:5])

s2 = "Good"
s3 = "Morning"
print(s2 +" "+ s3)

s4 = "python"
s5 = "PROGRAMMING"
print(s4.upper())
print(s5.lower())

s6 = "bananas"
print(s6.count('a'))

s7 = "Hello World"
substring = "World"
print(s7.find(substring))

s8 = "I love Java"
print(s8.replace("Java","Python"))

s9 = " OpenAI ChatGPT "
print(s9.strip())

s10 = "hello world"
print(s10[:5:-1])
print(s10[5::-1])

s11 = "I\tlove\tPython"
print(s11.replace('\t'," "))

s12 = "red,green,blue,yellow"
print(s12.replace(",", "-").split())

s13 = "python java aws cloud"
words = s13.split()
result = ",".join(words)

s14 = "c,o,d,e,n,e,r,a"
result = s14.replace(",", "")
print(result)

s15 = "Learn@Python@With@Fun"
result = s15.replace("@", " ")
print(result)

s16 = "banana"
count = s16.count("na")
print(count)

s17 = "Python Programming"
index = s17.find("gram")
print(index)

s18 = "This is Python Python is easy"
result = s18.replace("Python", "Java", 1)
print(result)

s19 = "openAI,chatGPT,python"
items = s19.split(",")
result = " | ".join(items)
print(result)

s20 = "Mississippi"
count = s20.count("ss")
print(count)

