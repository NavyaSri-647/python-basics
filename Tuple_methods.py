tuple1 = (9,2,8,3,1,0,10)
print("Initial tuple: ", tuple1)

#to find length of tuple
print("Length of tuple1: ", len(tuple1))

#to find index of an element
print("Index of 8: ", tuple1.index(8))

#to count occurrences of an element
print("Count of 2: ", tuple1.count(2))

#to check if an element is present
print("Is 10 in tuple1? ", 10 in tuple1)

#slicing
print(tuple1[:3])
print(tuple1[2:5])
print(tuple1[4:])
print(tuple1[0:7:2])   #using step

#tuple concatenation
tuple2 = (20,30,40)
new_tuple = tuple1 + tuple2
print("After concatenation: ", new_tuple)

#tuple repetition
print("Repeated tuple: ", tuple2 * 2)

#nested tuple
nested_tuple = ((1,2), (3,4), (5,6))
print("Nested tuple: ", nested_tuple)

#to convert tuple into list
list1 = list(tuple1)
print("Tuple converted to list: ", list1)

#to convert list into tuple
tuple3 = tuple(list1)
print("List converted to tuple: ", tuple3)
