import numpy as np
A=np.array([[12,7,3],[4,5,6],[7,8,9]])       #this is 3*3 matrix
B=np.array([[5,8,1,2],[6,7,3,0],[4,5,9,1]])    #this is 3*4 matrix
result=np.array([[0,0,0,0],[0,0,0,0],[0,0,0,0]])       #isme matrix ka order btana h dono upr k matrix ko dekh k 3*4
result=np.dot(A,B)           #np.dot main notation of multiplication of matrix
print(result)




#if the matrix of order 2*2 
A=np.array([[1,2],[3,4,]])
B=np.array([[5,6],[7,8]])
result=np.array([[0,0],[0,0]])
for i in range (2):
    for j in range(2):
        result[i][j]=(A[i][0]*B[0][j]+A[i][1]*B[1][j])
        print("the final matrix is",result)

