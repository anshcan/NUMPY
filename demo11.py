#concatenate of 2d array 
import numpy as np
a=np.array([[10,20],[30,40]])
#print(a)
b=np.array([[1,2],[3,4]])
#print(b)
c=np.concatenate((a,b),axis=0)
print(c)