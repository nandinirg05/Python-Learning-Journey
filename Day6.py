#Print numbers from 1 to 20 that are divisible by 2.
#for i in range(1, 21):
 #   if i % 2 == 0:
  #      print(i)

#print odd numbers from 1 to 20.
#for i in range(1, 21):
 #   if i % 2 != 0:
  #      print(i)
#Find the sum of all even numbers from 1 to 10.
total = 0
for i in range(1, 11):
    if i % 2 == 0:
        total = total + i
print(total) 

#Find the sum of all odd numbers from 1 to 10.
#total = 0
#for i in range(1, 11):
 #   if i % 2 != 0:
  #      total = total + i
#print(total) 

#Print numbers from 1 to 20 that are divisible by 3.

for i in range(1, 21):
    if i % 3 == 0:
        print(i)

#Find the sum of numbers divisible by 3 from 1 to 20.
total = 0
for i in range(1, 21):
    if i % 3 == 0:
        total = total + i
print(total) 

#Print numbers from 1 to 30 that are:
for i in range(1, 31):
    if i % 3 == 0 and i % 2 == 0:
        print(i)

#Print numbers from 1 to 50 that are divisible by 5 but NOT divisible by 10.
for i in range(1, 51):
    if i % 5 == 0 and i % 10 != 0:
        print(i)
