set1 = {9,2,8,3,1,0,10}
print("Initial set: ", set1)

#to add an element
set1.add(4)
print("After adding: ", set1)

#to update the set with multiple elements
set1.update([20,30])
print("After updating: ", set1)

#to remove an element
set1.remove(0)
print("After removing 0: ", set1)

#to discard an element
set1.discard(100)   #does not show error if element not found
print("After discarding 100: ", set1)

#to remove a random element
set1.pop()
print("After popping: ", set1)

#to copy the set
copy_set = set1.copy()
print("Copied set: ", copy_set)

#to find length of set
print("Length of set1: ", len(set1))

#to check if an element is present
print("Is 10 in set1? ", 10 in set1)

#another set
set2 = {5,10,15,20}

#union of sets
print("Union: ", set1.union(set2))

#intersection of sets
print("Intersection: ", set1.intersection(set2))

#difference of sets
print("Difference: ", set1.difference(set2))

#symmetric difference
print("Symmetric Difference: ", set1.symmetric_difference(set2))

#to clear the set
set1.clear()
print("After clearing set1: ", set1)
