#we can use '\' for line continuation
total=1+2+3+\
4+5+6
print(total)
print("#")

total2="Hi" + " " + "Iam" + " "+ \
"ameen"
print(total2)

#Printing multiple statements in single line using ';'
x=5;y=4;z=6;res=x+y+z
print(res)

#for Loops
#it will iterate over a 'range' and it will iterate over 'string'
# for i in range(5):
#   print(i)

for j in range(1, 5, 2): #(start: Stop: Step)
  print(j)

for k in range(6, 1, -1):
  print(k)

# for l in range(6, 1, -2):
#   print(l)

# for m in range(1, 6):
#   print(m)

str1="Ameen"
for val in str1:
  print(val)

for index_val in range(len(str1)):
  print(index_val)

#While loop continues to execute as long as condition is True
count=0
while count<5:
  print(count)
  count+=1

while count %2==0:
  print(count)
  count+=1
  
#Loop control statements
#Break: It exists the Loops prematurely when conditions matches
for i in range(5):
  if i==3:
    break
  print(i) #it will print (0,1,2 only as index is 2=3 Value)

#Continue: It skips the current iteration and continues with the next
for j in range(5):
  if j==3:
  #if i%2==0:
    continue
  print(j) #it will print (0,1,2,4 as index is 2=3 Value, it will skip the index 3)

#Pass: Its null operation, it does nothing
for k in range(5):
  if k==3:
    pass
  print(k) #it will print (0,1,2,3,4)

#Nested loops: A loop inside a loop 
#It will start with the outside loop first then it will complete inside loops untill its completed, then it will go to outside loop and iterates with inside loop
for i in range(3):
  for j in range(3):
    print(f"i={i} and j={j}")