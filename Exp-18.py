import numpy as np

a=np.array([1,2,3])
b=np.array([[1,2],[3,4]])
c=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

print(a)
print(b)
print(c)

print(b.reshape(4,1))
print(b[0:2,0:1])