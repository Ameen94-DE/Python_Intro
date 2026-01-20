#Sets : They are unordered,Mutable and dont allow duplicates
my_set={1,2,3,4,5}
print(my_set)

#Operations
#1. Adding
my_set.add(6)
print(my_set)

#2. Removing
my_set.remove(3)
print(my_set)

#3. Discard : it wont through an error even if we dont have the element
my_set.discard(11)
print(my_set)

#4. Pop : removes 1st element from set
print(my_set.pop())
print(my_set)

#5. Clear
# my_set.clear()
# print(my_set)

#6.1 Set Memberships
print(3 in my_set)
print(6 in my_set)

#6.2 Union 
set1={1,2,3,4,5}
set2={4,5,6,7,8}
union_set=set1.union(set2)
print(union_set)

#6.3 Intersection
intersection_set=set1.intersection(set2)
print(intersection_set)

#6.4 Intersection_update 
set1.intersection_update(set2)
print(set1)

#6.5 Difference
difference_set=set1.difference(set2)
print(difference_set)

#6.6 Symmetric difference
symmetric_difference_set2=set1.symmetric_difference(set2)
print(symmetric_difference_set2)

symmetric_difference_set1=set2.symmetric_difference(set1)
print(symmetric_difference_set1)

#7 Sets Methods 
#7.1 issubset : It will give check weather both sets are common
set3={1,2,3}
set4={3,4,5}
issubset_1=set3.issubset(set4)
print(issubset_1)

#7.2 issuperset : It will give true only if set5 contains in set6 or else it will give false
set5={3,4,5,6}
set6={3,4,5}
issuperset_1=set5.issuperset(set6)
print(issuperset_1)