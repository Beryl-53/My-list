#Create an empty list
from operator import index
my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("List after appending elements:", my_list)

my_list.insert(1,15)
print("List after inserting 15:",my_list)

my_list.extend([50,60,70])
print("List after extending:",my_list)

my_list.pop()
print("List after removing last element:",my_list)

my_list.sort()
print("List after sorting:",my_list)

index = my_list.index(30)
print("The index of 30 in my list is:",index)
print("Final list:",my_list)



