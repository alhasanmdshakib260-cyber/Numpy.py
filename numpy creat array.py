import numpy as np
arr =np.array([1,2,3,4,5])
print(arr)
print(type(arr))

import numpy as np
arr=np.array((1,2,3,4,5))
print(arr)

import numpy as np
arr=np.array(42)
print(arr)

import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)

import numpy as np
arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr)

import numpy as np
arr=np.array([[[1,2,3],[4,5,6],[1,2,3]]])
print(arr)

a=np.array(42)
b=np.array([1,2,3,4,5])
c=np.array([[1,2,3],[4,5,6]])
d=np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim) 

import numpy as np
arr=np.array([1,2,3,4],ndmin=5)
print(arr)
print('number of dimension:',arr.ndim)