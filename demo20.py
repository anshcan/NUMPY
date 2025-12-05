#Sorting on 2D Array 
import numpy as np 
a=np.array([[3,2,6],[56,5,9]])
#result=np.sort(a,axis=0) #sorting column wise
result=np.sort(a,axis=1) #sorting row wise
print(result)