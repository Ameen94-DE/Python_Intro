# Program to find common characters in two strings
str1=input("Enter the first string: ")
str2=input("Enter the second string: ")
print(str1)
print(str2)

s1=set(str1)
s2=set(str2)

lst=s1 & s2
print(lst)

# Another method
s1="ameen"
s2="ahamed"
lst=set(s1) & set(s2)
print(lst)

#count freq of words
def freq_words():
  str=input("Enter a string: ")
  l1=str.split()
  d={}

  for i in l1:
    if i not in d.keys():
      d[i]=0
    d[i]=d[i]+1

  print(d)

freq_words()

#Calculate sum of first N natural numbers
n=10
sum=0
count=1

#using While loop
while count<=n:
  sum=sum+count
  count=count+1 #count+=1
print(sum)

#Using For loop
sum=0
for i in range(1, n+1):
  sum=sum+i
print(sum)

#Prime numbers between 1 & 10
for num in range(1, 11):
  if num>1:
    for i in range(2, num):
      if num%i==0:
        break
    else:
      print(num)

#Determine leap year
year=int(input("Enter the year: "))

def leap_year(year):
  if year % 4 == 0:
    if year % 100 == 0:
      if year % 400 == 0:
        print(f"{year} is a leap year")
      else:
        print(f"{year} is not a leap year")
  else:
    print(f"{year} is a leap year")
print(leap_year(year))


#calculator program
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
operators = input("Enter the operator: ")

if operators == '+':
  res=num1+num2
  print(f"Addition of {num1} and {num2} is {res}")
elif operators == '-':
  res=num1-num2
  print(f"Subtraction of {num1} and {num2} is {res}")
elif operators == '*':
  res=num1*num2
  print(f"Multiplication of {num1} and {num2} is {res}")
elif operators == '/':
  res=num1/num2
  print(f"Division of {num1} and {num2} is {res}")
else:
  print("Invalid operator")

print("result is :", res)


#Ticket game
age=int(input("Enter your age: "))
is_student=input("Are you a student? (yes/no): ").lower()

def ticket_game(age, is_student):
  if age<5:
    price='Free'
    print(f"You are {age} years old and hence your ticket price is {price}")
  elif age>=5 and age<=12:
    if is_student=='yes':
      price='$10'
      print(f"You are {age} years old and hence your ticket price is {price}")
    else:
      price='$15'
      print(f"You are {age} years old but your not student and hence your ticket price is {price}")
  elif age<=17:
    if is_student=='yes':
      price='$20'
      print(f"You are {age} years old and hence your ticket price is {price}")
    else:
      price='$25'
      print(f"You are {age} years old but your not student and hence your ticket price is {price}")
  elif age<=60:
    if is_student=='yes':
      price='$30'
      print(f"You are {age} years old and your a senior citizen hence your ticket price is {price}")
    else:
      price='$10'
      print(f"You are {age} years old and your a senior citizen and hence your ticket price is {price}")

  else:
    price='$50'
    print(f"You are {age} years old and hence your ticket price is {price}")

print(ticket_game(age, is_student))


