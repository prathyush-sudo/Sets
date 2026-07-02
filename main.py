# starting with sets
my_set = {1, 2, 3, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}
my_set = {1, 2, 3, 4, 5, 5}  # Duplicate values are ignored
print(my_set)  # Output: {1, 2, 3, 4, 5}
num_set = {1.0, 2.0, 3.0,('tuple1', 4.0, 5.0),200}
print(num_set)  # Output: {1.0, 2.0, 3.0, ('tuple1', 4.0, 5.0), 200}
my_set = set ([1,2,3,4,5])
print(my_set,"\n")  # Output: {1, 2, 3, 4, 5}
my_set = set([1,2,3,4,5])
print("original set:",my_set,"\n")  # Output: {1, 2, 3, 4, 5}
my_set.pop()  # Removes and returns an arbitrary element from the set
print("set after pop:",my_set,"\n")  # Output: {2, 3, 4, 5}
