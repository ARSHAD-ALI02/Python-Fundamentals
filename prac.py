# Exercise problems

'''
for x in range(3,21,2):
    print(x, end=" ")

print("\n")


for x in range(3,31,3):
    print(x, end=" ")



import random
import statistics

number = random.sample(range(1,51), 10)

print(number)

mean_value = statistics.mean(number)

print(mean_value)




import random
import statistics

number = random.sample(range(1,21), 5)

print(number)

mean_value = statistics.mean(number)

print(mean_value)



pakistani_dishes = ["biryani", "nihari", 'karahi','seekh kabab']

pakistani_dishes.append('mutton')
pakistani_dishes[2] = 'chicken karahi'
pakistani_dishes.remove('nihari')

for i in pakistani_dishes:
    print(i)
'''

rows = 3
columns = 5

for i in range(rows):
    for j in range(columns):
        print("*", end=" ")
    print()