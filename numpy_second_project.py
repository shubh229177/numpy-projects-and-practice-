import numpy as np 
# create array from 1 to 200 only having multiples of 7
array = np.arange(7,201,7)
print(array)

# create an array of matrix(5,5) and print its sum , row wise sum , column wise sum

matrix = np.random.randint(1,10,size=(5,5))
print("Matrix:\n",matrix)
print('sum of all elements are :',np.sum(matrix))
print('row wise sum :',np.sum(matrix,axis = 1))
print('column wise sum :', np.sum(matrix, axis = 0 ))

#create a random 3x3 matrix and find its determinant
matrix_3x3 = np.random.random((3, 3))
determinant = np.linalg.det(matrix_3x3)
print("3x3 Matrix:\n", matrix_3x3)
print("Determinant:", determinant)

# craete an array of 20 numbers and reverse its first 5 elements
arr_20 = np.arange(20)
arr_20[:5] = arr_20[:5][::-1]
print('array after reversing first 5 elements :', arr_20)

# ceate an array from 1 to 100 and put even number as 0 and odd number as 1 by vectorized operations
arr_100 = np.arange(1,101)
arr_100 = np.where(arr_100 % 2 == 0, 0,1)
print('array with even numbers as 0 and odd numbers as 1 :', arr_100)

# create an random matrix of 5x5 and find its min max and index of min and max
matrix_5x5 = np.random.random((5, 5))
min_value = np.min(matrix_5x5)
max_value = np.max(matrix_5x5)
min_index = np.unravel_index(np.argmin(matrix_5x5), matrix_5x5.shape)
max_index = np.unravel_index(np.argmax(matrix_5x5), matrix_5x5.shape)
print("5x5 Matrix:\n", matrix_5x5)
print("Min value:", min_value, "at index", min_index)
print("Max value:", max_value, "at index", max_index)

# create for 4x4 matrix in which diagnoal =  random and remeaning = 0 

diag_vals = np.random.random(4)
diag_mat = np.diag(diag_vals)

print('4x4 diagonal matrix:\n', diag_mat)

diag_mat2 = np.zeros((4, 4))
np.fill_diagonal(diag_mat2, np.random.random(4))
print('4x4 diagonal matrix (method 2):\n', diag_mat2)

# create an array and all values >   the mean should be double
array12 =  np.array([1,2,3,5,8,3,2])
print('Befor:',array12)
mask = array12 > array12.mean()
array12[mask] *=2
print('after :',array12)

# create random array of 50 temperature values between 10-40 range and find coldest value and find hottest value and number of count betwwn 20-30

temp_values = np.random.uniform(10, 40, 50)
print('Random temperature values between 10-40 :',temp_values)
coldest = np.min(temp_values)
print('Coldest temperature values :',coldest)
hottest = np.max(temp_values)
print('Hottest temperature values :',hottest)
count_20_30 = np.sum((temp_values >=20)&(temp_values <= 30))
print('Number of temperature values between 20-30 :',count_20_30)

# create an array and find Z-score for each value in the array(vectorized)
array_102 = np.arange(1,11)
print('Original array :',array_102)
mean = np.mean(array_102)
print('Mean of array :',mean)
std = np.std(array_102)
print('Standard deviation of array :',std)
z_scores = (array_102 - mean) / std
print('Z-scores of array :',z_scores)

# craete an array and split them and three equal parts
array_103 = np.arange(1,10)
split_arrays = np.split(array_103,3)
print('Original array :',array_103)
print('Split arrays into three equal parts :',split_arrays)

# create an 5x5 matrix and rotate it 90 degree clockwise
matrix_102 = np.random.randint(1,10,size=(5,5))
print('Original 5x5 matrix :\n',matrix_102)
rotated_matrix = np.rot90(matrix_102, k= 1)
print('Rotated matrix by 90 degree clockwise :\n',rotated_matrix)

# create an array and window = 4 and  convert to moving average 

arr_ma = np.array([1,2,3,4,5,6,7,8,9,10])
window = 4
moving_avg = np.convolve(arr_ma, np.ones(window)/ window,mode='valid')
print('Orginal array:', arr_ma)
print('Moving average(window =4 ):', moving_avg)

# detect the outliers (mean +- 2*std) . print aoutlier value then repalce it with mean 
arr_outlier =  np.array([10,12,12,13,12,14,13,100,12,11,13,12])
mean = np.mean(arr_outlier)
std = np.std(arr_outlier)
threshold  = 2 * std 
outlier_mask = np.abs(arr_outlier - mean) > threshold
outliers = arr_outlier[outlier_mask]
print('Outlier values :', outliers)
arr_outlier[outlier_mask] = mean
print('Array after replacing outliers with mean :', arr_outlier)

# create an 1000 random numbers and count how many are mean , < mean , close to mean (diffrence < 0.1)
arr_random = np.random.random(1000)
mean =  np.mean(arr_random)
count_equal_mean = np.sum(arr_random == mean)
count_less_mean = np.sum(arr_random < mean)
count_close_mean = np.sum(np.abs(arr_random - mean)< 0.1)
print('Count of numbers equal to mean :',count_equal_mean)
print('Count of numbers less than mean :',count_less_mean)
print('Count of numbers close to mean (difference <0.1) :',count_close_mean)

# create an array for cricket random 20 values of 0-150 and find strike rate 
cricket_runs = np.random.randint(0,151,20)
print('Cricket runs scored in 20 matches :',cricket_runs)
total_runs = np.sum(cricket_runs)
strike_rate = (total_runs / (20 * 150)) * 100
print('Total runs scored :',total_runs)
print('Strike rate :',strike_rate)
