#Dictionaries: These are unorderd, Immurable data types, which represents by key-value pairs in curly braces
student={'name':'Ameen', 'age':32, 'city':'Mysore'}
print(student)

#1.1 Accessing dict elements:
print(student['name'])
print(student['city'])

#1.2 By using get method
print(student.get('name'))
print(student.get('lastname', 'Not Available'))

#1.3 Keys() method -> print all indexes(keys)
print(student.keys())

#1.4 Values() method -> print all values
print(student.values())

#1.5 items() method -> prints all keys-values
print(student.items())

#2 Modifying dicts 
#2.1 Add 
student['skills']='PySpark'
student['grade']='C1'
student['Address']='Bang'
print(student)

#2.2 Delete
del student['Address']
print(student)

#3 Shallow copy using dicts
student_copy=student.copy()
student_copy['name']='Sharif'
print(student_copy)
print(student)

#4 Iteration with dictionaries
for key in student:
  #print(key)
  print(key, student[key])

for value in student.values():
  print(value)

for key, value in student.items():
  print(key, value)
  print(f"{key} : {value}")

#5 Nested Dictionaries
students={
    "student1":{"name":"Ameen", "age":"32", "city":"Mysore"},
    "student2":{"name":"Sharif", "age":"27", "city":"Lucknow"},
    "student3":{"name":"Tariq", "age":"24", "city":"Vaniyambadi"}
}

print(students)
print(students['student2']['age'])
print(students['student1']['city'])

#6 Iterations in nested dicts
for key, value in students.items():
  print(f"{key}:{value}")
  for key1, value1 in value.items():
    print(f"{key1}:{value1}")

#7. Dictionary compreshnions
squares={x:x**2 for x in range(1, 6)}
print(squares)

evens={x:x**2 for x in range(1, 11) if x%2==0}
print(evens)

#7.1 Appending into new empty dict
numbers={1, 2,2,3,3,4,4}
freq={}

for num in numbers:
  if num in freq:
    freq[num]+=1
  else:
    freq[num]=1
print(freq)

#7.2 Merge 2 dictionaries
dict1={'a':1, 'b':2}
dict2={'b':3, 'c':4}

dict1.update(dict2)
print(dict1)

merged_dict={**dict1, **dict2}
print(merged_dict)