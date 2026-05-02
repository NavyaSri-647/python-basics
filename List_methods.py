list = [9,2,8,3,1,0,10]
print("Initial list: ", list)

#to insert at end
list.append(4)
print("After appending: ", list)

#to insert at a specific index
list.insert(2, 5)
print("After Inserting: ", list)

#to extend the list
list.extend([10,20])
print("After extending: ", list)

#removes the last element
list.pop()
print("After popping: ", list)

#to pop at a specific index
list.pop(2)
print("After popping at index 2: ", list)

#to remove a value
list.remove(0)
print("After removing: ", list)

#to find an element at an index
print("Number at index 2: ", list.index(2))

#to count the number of times a value occurs
print("Count of 10: ", list.count(10))

#to find the sorted list
list.sort()
print("Sorted list: ", list)

#reversed list
list.reverse()
print("Reversed list: ", list)

#to copy the list
copy_list = list.copy()
print("Copied list: ", copy_list)

#to make the list empty
list.clear()
print("After clearing the list: ", list)

list2 = [1,2,3]

#to find length of list
print("Length of list2: ", len(list2))

#to find if a number is in the list(returns boolean)
print("Is 15 in list2? ", 15 in list2)

#SLICING
nums = [1,2,3,4,5]

print(nums[:3])
print(nums[1:4])
print(nums[3:])
print(nums[0:8:2])   #using step
