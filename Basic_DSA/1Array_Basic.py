######## Basic Template to take input ############

# def get_integer(prompt):
#     while True:
#         try:
#             return int(input(prompt))
#         except ValueError:
#             print("Invalid input. Please enter a valid integer.")


# def get_input():
#     arr_len = get_integer("Enter the array length: ")

#     if arr_len < 0:
#         print("Array length cannot be negative.")
#         return get_input()

#     user_arr = []

#     for i in range(arr_len):
#         value = get_integer(f"Enter {i + 1} value: ")
#         user_arr.append(value)

#     print("Entered array:", user_arr)

#     k = get_integer("Enter the value of right shift: ")
#     print("Right shift:", k)

#     return user_arr, k



# 1. Find the maximum and minimum elements:
# Approaches:
# 1. sort then fetch first and last element = O(nlogn)
# 2. While iterating use two variable for max and min = O(n) , using the 'import sys' internal library and using sys.maxsize and -sys.maxsize-1
# 3. using built in min() and max() = O(nlogn)


# 2. Reverse an array:
# Approaches:
# 1. Using two pointer = O(n/2) = o(n)
# 2. using reverse slicing = O(n)
# 3. Using list.reverse() = O(n) = in-place
# 4. Using Reversed(list) class = O(1) because it yield the values and return an iterator.Although while consuming O(n).


# 3. Check if an array is sorted:
# Approach:
# 1. While iterating Keep checking the next element , if any of them is smaller not sorted. 


# 4. Rotate an array by k positions to right side:
# Approaches:
# 1. Remove the last element of the array one by one and insert it at the beginning, repeating this process k times. This effectively performs a right rotation by k positions.use insert and pop methods. time complexity O(n*k) space O(1)
# 2. Reversal Algorithm = This approach rotates the array in-place using three reversals.
# In first pass = rotate from 0 -> n-1
# In second pass = rotate from 0 -> k-1
# In thirs pass = rotate from k -> n-1
# Note = Reverse using the tuple unpacking or two pointer for O(n) complexity.

# 5. Find the second largest element:
# 1. Convert it into set to remove duplicates and then handle the edge case of length less that 2.Then sort descending and give second index value.time = O(nlogn), space = O(n)
# 2. Convert it into set to remove duplicates and then handle the edge case of length less that 2.Then using two variable one for storing first_max , second_max value.Start iterating from second index while keeping the 0th index considering as your first_max, then simply check if the number is greather than first_max is yes , simply store first_max value as second_max and update the first max value elif check if the value is greather that second value store it as second_max.time = O(n), space = O(n) 
# 3. No need to use set simply just update the second_max check condition with checking greather that second_max + need to less that first_max , if not the it simply means a duplicate skip it.Time = O(n), space = O(1)

# 6. Find the duplicates records:
# 1. Using hashmap or dictonary in python to count the frequency and return the keys whose count is strictly more that 2.Time = O(n) , space = O(n).
# 2. Using two sets one for seen() and one for duplicates.Time = O(n) , space = O(n)

# 7. Remove duplicates from a sorted array:
# 1. Used sorted(set()). Time = O(nlogn),space O(n)
# 2. Simply iterate using while loop and check if next element is equal then pop but not update the point.Only update the pointer if next element is greater than and stop at last element.Time = O(n^2),space O(1)
# 3. Using two pointer i stays at 0 and j loop starts from 1 and simply iterate and check if arr[i] == arr[j] skip if not simply make i+1 and swap the value arr[i] = arr[j].Time = O(n),space O(1)


