numbers = {10, 20, 10, 30, 20}
print(numbers)

fruits = {"apple", "banana", "mango"}
print(fruits)

colors = {"red", "blue", "red", "green"}
print(len(colors))


fruits = {"apple", "banana"}

fruits.add("mango")

print(fruits)


numbers = {10, 20, 30}
numbers.add(40)
print(len(numbers))

fruits = {"apple", "banana", "mango"}

fruits.remove("banana")

print(fruits)


numbers = {5, 10, 15, 20}
numbers.remove(10)

print(len(numbers))

subjects = {"Maths", "English", "Science"}
subjects.add("Python")
subjects.remove("Maths")

print(len(subjects))


fruits = {"apple", "banana", "mango"}

print("banana" in fruits)
print("orange" in fruits)



#Create a set called animals containing:

#dog, cat, dog, lion, cat

#Then:
#1. Print the set.
#2. Add "tiger".
#3. Remove "lion".
#4. Print the length.
#5. Check whether "cat" exists.

animals={"dog","cat","dog","lion","cat"}
print(animals)
animals.add("tiger")
animals.remove("lion")
print(len(animals))
print("cat" in animals)



#Create a set named cities with these values:

#Bengaluru, Mumbai, Delhi, Bengaluru, Chennai

#Now complete these tasks:
#1. Print the set.
#2. Add "Hyderabad".
#3. Remove "Mumbai".
#4. Check whether "Delhi" exists.
#5. Print the total number of items.

cities = {"Bengaluru", "Mumbai", "Delhi", "Bengaluru", "Chennai"}
print(cities)
cities.add("Hyderabad")
cities.remove("Mumbai")
print("Delhi" in cities)
print(len(cities))


a = set()