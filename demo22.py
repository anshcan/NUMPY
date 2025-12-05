import numpy as np
a=np.matrix([[1,2],[3,4]])
b=np.matrix([[11,12],[10,20]])
print("add-",(a+b))
print("----------------------------------------")
print("sub-",(a-b))
print("----------------------------------------")
print("multiply-",(a*b))
print("----------------------------------------")
print(a.T) #transpose of matrix 
print("----------------------------------------")
print(a.I) #inverse of matrix
print("----------------------------------------")
print(a@b) #matrix multiplication