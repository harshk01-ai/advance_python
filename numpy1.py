import numpy as np

a = np.array([1, 2 ,3 ,4])

print('array',a)
print('datatype',type(a))

# total element in array
print('total elements',a.size)

# dimansions of array
print('dimansions',a.ndim)

# shape of array 
print('count row and column',a.shape)

# fuction in numpy
# Zeros()

a =np.zeros(6).reshape(2,3)
print(a)

# Ones()
a = np.ones(3)
print(a)

#eye()
a = np.eye(3)
print(a)

# diag()
a= np.diag([1,2,3])
print(a)

# random module

# a.) randint() :- it will create random number
a = np.random.randint(1,10,5)
print('random number:',a)

# b.) rand() :- it will create random number 0-1 range
a =np.random.rand(5)
print('random number in 0 to 1:',a)

# c.) seed():- it will fix our random generated data
np.random.seed(5)
a = np.random.randint(1,10,6)
print('fix random data:',a)

# opration on array
# 1. arange() : it work like for loop in numpy
a=np.arange(1,12,1)
print('array',a)

# 2. Reshaping condition 
# n(row) * n(column) = n(total elements)
a=np.arange(1,13,1).reshape(3,4)
print('array',a)

# linspace() :- it will return same gap value in a given range
a = np.linspace(1,10,5)
print(a)

# unique() :- (arr,return_index,return_count)
a = [1,2,2,2,3,4]       
b = np.unique(a)
print(b)

# hstack() and vstack()
# hstack() :- it will add 2 or more array in horizontally

a = np.arange(1,5).reshape(2,2)
b = np.arange(5,9).reshape(2,2)
c = np.arange(9,13).reshape(2,2)
hh = np.hstack((a,b,c))
print(hh)
vv = np.vstack((a,b,c))
print(vv)