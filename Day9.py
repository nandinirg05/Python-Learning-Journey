fruits = ("apple", "banana", "mango")

print(fruits[0])
print(fruits[1])


#Create a tuple containing these subjects:

#Python, Maths, English, Science, DBMS

#Then:
#1. Print the first subject.
#2. Print the last subject.
#3. Print the total number of subjects using len().

subjects =("Python", "Maths", "English", "Science", "DBMS")
print(subjects[0])
print(subjects[4])
print(len(subjects))

a = (1, 2, 3)
b = (4, 5)

c = a + b
print(c)


numbers = (1, 2)
print(numbers * 3)


a = ("Python", "Java")
b = ("C", "C++")

print(a + b)

numbers = (2, 4)
print(numbers * 3)

a = (10,)
print(type(a))

#create the tuple
#Complete these tasks:
#1. Print the first item.
#2. Print the last item.
#3. Print the length.
#4. Create another tuple (60, 70) and join it with numbers.
#5. Print numbers three times using *.

g1 = (10,20,30,40,50)
print(g1[0])
print(g1[4])
print(len(g1))
g2 = (60,70)
g3 = g1 + g2
print(g3)
print(g1*3)