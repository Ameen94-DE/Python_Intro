#Data Types
#1: List: Lists are ordered, mutable collection of items
lst=["Ameen", "Sharif", "Tariq", 32, 27, 24]
print(lst)
print(type(lst))

#we can access using elements
print(lst[0])
print(lst[3])
print(lst[-5])

#Modify list
lst[3]=31
lst[1]='Mohammad Sharif'
print(lst)

#Append: Adding by default into the list at end of index
lst.append("None")
print(lst)

#Insert: Adding into list using at index position
lst.insert(3, "Farooq")
print(lst)

#Remove: Removing the element
lst.remove("None")
print(lst)

#Pop(): last element get removed
lst.pop()
print(lst)

#Index: It print the index of an element
print(lst.index("Ameen"))

#Count
print(lst.count("Ameen"))

#Sort()
lst2=[1,3,1,2,3,5,4,6]
lst2.sort()
print(lst2)

#Reverse()
lst2.reverse()
print(lst2)

#Clear()
lst2.clear()
print(lst2)


#List Comprehensions


#Slicing List:
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[2:5])
print(numbers[:5])
print(numbers[:])
print(numbers[::-1])
print(numbers[::2])

#Iterate over list
fruits=["apple", "banana", "orange", "mango"]
for fruit in fruits:
  print(fruit)

#Iterate with index
for index, fruit in enumerate(fruits):
  print(index, fruit)

#List comprehnsives: Concise way to write list in 1 line
#Syntax-> [expression for items in iterables if condition]
lst=[]
lst2=[x**2 for x in range(10)]
print(lst2)

num=10
lst3=[x**2 for x in range(10) if num%2==0]
print(lst3)

#nested comprehnsions
lst1=[1,2,3,4]
lst2=['a', 'b', 'c', 'd']

pair=[[i,j] for i in lst1 for j in lst2]
print(pair)

#count
words=["hello", "World", "Python"]
length_words=[len(word) for word in words]
print(length_words)
