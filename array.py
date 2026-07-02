# Array operations in Python
import array as arr
ar_array = arr.array('i', [1, 2, 3, 4,2,3,4,5, 5])
print("original array:", str(ar_array))
print("number of occurences of 2 in the array:", ar_array.count(2))  
ar_array.reverse()  # Reverses the array in place
print("reversed array:", str(ar_array))