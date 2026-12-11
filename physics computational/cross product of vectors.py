import numpy as np
list1=[1,2,3]
vector1=np.array(list1)     #convert list into array
list2=[6,8,2]
vector2=np.array(list2)     #convert list into array
cross_product=np.cross(vector1,vector2)      # np.cross
print(" the dot product is",cross_product)