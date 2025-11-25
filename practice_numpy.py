# 1 se 100 tak numbers ka NumPy array banao.

# Array ka shape, size, datatype print karo.

# Ek 3×4 zero matrix banao.

# Ek 4×4 identity matrix banao.

# Ek array ko 1D se 2D (reshape) karo.

# Ek array ka mean, median, std nikalo.

# Random integers (0–10) se 5×5 matrix banao.

# 1D array ka reverse print karo.

# 1 se 50 tak even numbers ka array banao.

# Ek array ko flatten karo.

# question no.1
import time 
import numpy as np 
a = np.arange(101)
print(a)

# question no.2
b = np.arange(12).reshape(3,4)
print(b)
print(b.shape)
print(b.size)
print(b.dtype)

# question np.3
c = np.zeros(12).reshape(3,4)
print(c)

print('done here ')
# question no.4
indentity = np.identity(4)
print(indentity)
 
#  question np.5
arr =  np.array([1,2,3,4])
print(arr.reshape(2,2))

# question no.6
arr2 = np.arange(32).reshape(4,8)
print(arr2.mean())
print(arr2.std())
print(np.median(arr2))


# question no. 7
arr3 = np.random.randint(0,11, size = (5,5))
print(arr3)

# question no. 8
arr4 = np.arange(14)
print(arr4)
print(arr4[::-1])
print(np.flip(arr4))

# question no.9 
arr4 = np.arange(2,51,2)
print(arr4)

# question no.10
arr5 = np.arange(12)
for row in arr5.flatten():
    print(row)

# 10 se 50 tak ke numbers ka array banao aur har 5th element ko 999 set karo.

# Ek 5×5 random matrix banao aur jitne numbers > 0.5 hain unko count karo.

# 2 arrays ka dot product calculte karo.

# Ek 6×6 matrix me main diagonal ki values print karo.

# Ek 1D array se duplicate values remove karo.

# 10 lakh random numbers banao aur unka mean std nikaalna speed test karo.

# Ek array me jitne bhi odd number hain unko -1 se replace karo.

# 2 arrays ko vertical aur horizontal stack karo.


# question no.10
arr6 = np.arange(10,51)
arr6[::5] = 999
print(arr6)


# question no.11
arr7 = np.random.random((5,5))
count = np.sum(arr7 > 0.5)
print(count)

# question no.12
num = np.arange(12)
num1 = np.arange(12)
print(np.dot(num,num1))
# question no.13
matrix = np.random.random((6,6))
digonal = np.diagonal(matrix)
print(digonal)

# question no. 14
arr10 = np.array([1,2,3,3,5,5,5,56,77,1,3,4,])
unique_vals, first_idx = np.unique(arr10,return_index=True)
unique = arr10[np.sort(first_idx)]
print(unique) 

# question n0.15
n = 1000000
t0 = time.perf_counter()
array = np.random.random(n)
t1 = time.perf_counter()
mean = np.mean(array)
mean_time = time.perf_counter() - t1
t2 = time.perf_counter()
std = np.std(array)
time = time.perf_counter() - t2
print(f"Mean: {mean},time taken {mean_time} Std: {std}, Time taken: {time} seconds")  

# question no.16  
array =  np.array([0,1,2,3,4,5,6,7,8,9])  # example array
print("Before:", array)
array[array % 2 ==1] = -1
print("After: ", array)

# question no.17
array1 = np.arange(1,13).reshape(3,4)
array2 = np.arange(13,25).reshape(3,4)
vstacked = np.vstack((array1,array2))
hstacked = np.hstack((array1,array2))
print(hstacked)
print(vstacked)

# 10×10 matrix banao jisme border = 1 ho, andar sab 0 ho.

# Ek array banao aur moving average (window=3) calculate karo.

# Ek 5×5 matrix ko normalize karo (0–1 range me).

# Ek array ka percentile (25, 50, 75) find karo.

# Broadcasting use karke 5×5 matrix ke har row me 10 add karo.

# 3 random arrays ko column-wise merge karo WITHOUT join/concat.

# Missing values (np.nan) ko column mean se fill karo.

# question no.18
matrix =  np.ones((10,10))
matrix[1:-1,1:-1] = 0
print(matrix)

# question no 19
arr_example = np.array([1,2,3,4,5,6,7,8,9])
window = 3 
moving_avg = np.convolve(arr_example, np.ones(window)/window, mode='valid')
print("Array:", arr_example)
print("Moving average (window=3):", moving_avg)

# question no.20
mat  =  np.random.randint(1,51 , (5,5))
nol_mat = (mat -mat.min()) / (mat.max() - mat.min())
print(nol_mat)

# question no.21

arr = np.arange(1,50)
percentiles = np.percentile(arr, [25,50,75])
print("Percentiles (25, 50, 75):", percentiles) 

