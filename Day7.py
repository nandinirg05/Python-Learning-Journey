fruits = ["banana","apple","papaya","orange"]
print(fruits[0])

animals = ["cat", "dog", "rabbit", "lion"]
print(fruits[3])

my_friends = ["Ananya", "Monisha", "MP", "Nandini"]

print(my_friends[0])
print(my_friends[3])

numbers = [10, 20, 30, 40, 50]

print(numbers[4])

friends = ["ananya","mp","monisha","nandini"]
friends[3]="rg"


print(friends)

friends = ["ananya","mp","monisha"]
friends.append("rg")
print(friends)

#list of three favourite foods and use append() to add a fourth food.
food = ["chicken","fish","curry"]
food.append("rasam")
food.remove("curry")
print(food)


subjects = ["Python", "Maths", "English", "DBMS"]
subjects.remove("Maths")
print(subjects)

food = ["chicken","fish","curry"]
print(len(food))


#write a program that:
#1. Creates a list of 4 favourite subjects.
#2. Prints the list.
#3. Adds one more subject using append().
#4. Removes one subject using remove().
#5. Prints the final list.
#6. Prints the total number of subjects using len().

subject = ["physics","chem","math","cs"]
print(subject)
subject.append("sci")
subject.remove("math")
print(subject)
print(len(subject))


numbers = [10, 20, 30, 40, 50]

numbers.append(60)
numbers.remove(20)
numbers[1] = 100

print(numbers)
print(len(numbers))