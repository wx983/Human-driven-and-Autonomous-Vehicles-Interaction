import numpy as np

arr1 = np.array([1,1, 2,2])
arr2 = np.array([3,3, 4,4])

#方法一：
#arr3 = np.hstack((arr1,arr2))
#print(arr3)
'''
[[1 1 3 3]
 [2 2 4 4]]'''
#方法二：
arr4 = np.vstack((arr1,arr2))
print('arr4:\n',arr4)
'''
arr4:
 [[1 1 3 3]
  [2 2 4 4]]
'''


a = [[1,1,2,3]]
print(np.array(a).reshape(-1))