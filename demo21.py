import numpy as np
a=np.array([10,20,30,40,50])
print(a)
#x=np.copy(a) #create new array 
x=a.copy()
print(x)
a[0]=11
print("AFTER MODIFICATION")
print(a)
print("VIEW MODE")
y=a.view()
print(y)