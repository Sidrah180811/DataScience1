import numpy as np
dataT= [("name", "S15"), ("class", "int"), ("height", "float")]
studentsDetails = [("james", 5, 4.7), ("Paul", 6, 5.0), ("Alice", 3, 4.5), ("Emily", 4, 4.8)]
students= np.array(studentsDetails,dtype= dataT)
print("Original array: ")
print(students)
print("Sort by height: ")
print(np.sort(students, order="height"))

array1= np.array([2,4,6,8,10])
print(array1)
print(array1[1])
print(array1[1:4])
print(array1.dtype)

array2 = np.array([1,3,5,7,9,11], dtype="S")
print(array2.dtype)
array4 = np.concatenate((array2,array1))
print(array4)
print(array2.reshape(2,3))

array3 = np.array([[1,3,5,7,9],
                   [2,4,6,8,10]])
print(array3.shape)
print(np.where(array1==8))