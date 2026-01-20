#Tuples - They are Ordered and Immutable , which makes them faster & different

numbers=(1,2,3,4,5,6)
print(numbers)
print(type(numbers))

#Accessing Tuples
print(numbers[0])
print(numbers[::-1])
print(numbers[0:4])

#Append
numbers * 3
print(numbers * 3)

#Immutable natures
#numbers[1]="K"
#print(numbers)

#Tuple methods
print(numbers.count(1))
print(numbers.index(3))

#Packing & Unpacking Tuple
#Packing tuple
packed_tuple=1, "Hello", 3.14
print(packed_tuple)

#Unpacking tuple
a, b, c=packed_tuple
print(a, b, c)
print(a)
print(b)
print(c)

numbers=(1,2,3,4,5,6)
first, *middle, last=numbers
print(first)
print(middle)
print(last)

#Nested Tuples
nested_tuple=((1,2,3), (4,5,6), (a,b,c))
print(nested_tuple[1][2])

#Iteration over nested tuples
for sub_tuples in nested_tuple:
  for items in sub_tuples:
    print(items, end=" ")
  print()

