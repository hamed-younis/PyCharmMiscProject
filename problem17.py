# numpy features 

## array dimension and data type

import numpy as np 

my_array1 = np.array([1,2,3,4,5])
print(my_array1)
print(type(my_array1))
print(my_array1.ndim)

print("#" * 50)

my_array2 = np.array([[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]])
print(my_array2)
print(type(my_array2))    ### type of the array
print(my_array2.ndim)     ### dimension of the array
print(my_array2[0:3, 0:2])  ### slicing the arraygit

print(id(my_array2[0])) ### compare data loction
print(type(my_array2)) ### compare data type    
print(my_array2.ndim)  ##customize dimension of the array
print(my_array2)

print("#" * 50)


## performance comparison between list , array memory use


import time   ##excution time comparison
import sys   ## size of elements in memory

elements = 100
my_list1 = range(elements)
my_list2 =range(elements)
my_array1 = np.arange(elements)
my_arrary2 = np.arange(elements)
start_list = time.time()
for n1,n2 in zip(my_list1,my_list2):
    print(n1 + n2)
list_result = [n1 + n2 for n1,n2 in zip(my_list1,my_list2)]
print(f"List size: {sys.getsizeof(my_list1)}")
print(f"List time: {time.time() - start_list} ")

print("#" * 50)


array_start = time.time()
for n1,n2 in zip(my_array1,my_arrary2):
    print(n1 + n2)              
print(f"Array size: {sys.getsizeof(my_array1)}")
print(f"Array time: {time.time() - array_start} ")
array_result = my_array1 + my_arrary2
print(array_result)


print("#" * 50)

## bytes 

my_array3 = np.arange(150)

print(my_array3)
print(my_array3.itemsize)     ### size of each element in bytes
print(my_array3.size)        ### total number of elements in the array
print(f"all byytes : {my_array3.size * my_array3.itemsize}")  ### total bytes used by the array

print("#" * 50)


## data type and control array

my_array4 = np.array([1, 2, 3, 4, 5])
my_array5 = np.array([1.5, 2.5, 3.5, 4.5, 5.5])
my_array6 = np.array(["osama", "ahmed", "ali", "mohamed"])

print(my_array4.dtype)  ### data type of the array
print(my_array5.dtype)  ### data type of the array
print(my_array6.dtype)  ### data type of the array

print("#" * 50)

### create array with specific data type

my_array4=np.array([1, 2, 3, 4, 5], dtype='f')
my_array5=np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype='i')
my_array6=np.array(['osama', 'ahmed', 'ali', 'mohamed'], dtype='i') ### this will raise an error because the data type is not compatible with the data

print(my_array4.dtype)
print(my_array5.dtype)
print(my_array6.dtype)  ### this will raise an error because the data type is not



###    change the data type of the array

my_array7 = np.array([1, 2, 3, 4, 5])
print(my_array7.dtype)
print(my_array7)

print("#" * 50)

my_array7 = my_array7.astype('f')
print(my_array7.dtype)
print(my_array7)

print("#" * 50)


my_array7 = my_array7.astype('bool')
print(my_array7.dtype)
print(my_array7)

print("#" * 50)

###    testing the array data type

my_array8 = np.array([100, 200, 300, 400, 500], dtype = 'f')
print(my_array8.dtype)
print(my_array8[0].itemsize)    ### size of each element in bytes

print("#" * 50)


my_array8 = my_array8.astype('f')     ### change to float64
print(my_array8.dtype)
print(my_array8[0].itemsize)    ### size of each element in bytes