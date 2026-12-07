import numpy as np
list1 = [1, 2, 3, 4]
vector1=np.array(list1)       #convert list into array
list2 = [5,6,7,8]
vector2=np.array(list2)       #convert list into array
sum_vector=np.add(vector1,vector2)      #np.add      
print("the sum of vectors is",sum_vector)