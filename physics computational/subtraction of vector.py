import numpy as np
list1=[1,2,3,4]
vector1=np.array(list1)       #convert list into array
list2=[6,8,2,9]
vector2=np.array(list2)       #convert list into array
subtract_vector=np.subtract(vector1,vector2)        #np.sub 
print("the subtraction of two vector",subtract_vector)