import numpy as np

temperature = np.array([
    18.5, 19.2, 20.1, 21.4, 22.0, 27.5, 28.1, 29.3, 30.5, 31.1,
    32.0, 33.3, 34.2, 29.9, 28.7, 27.9, 26.3, 24.1, 23.4, 22.5,
    19.8, 18.7, 17.9, 16.8, 15.4, 14.9, 13.7, 12.8, 11.9, 10.5
])

# min and max temperature

min_temp = np.min(temperature)
print('min temperature is :', min_temp)
max_temp = np.max(temperature)
print('max temperature is :', max_temp)

# sorting (asc & decs)

asc_order = np.sort(temperature)
print('ascending order :', asc_order)
desc_order = np.sort(temperature)[::-1]
print('descending order :', desc_order)

# unique values 

fisrt_idx = np.unique(temperature,return_index=True)
unique = temperature[np.sort(fisrt_idx[1])]
print('unique values are :', unique)

# outlier detecition

Q1 = np.percentile(temperature,25)
print('Q1 is :',Q1)
Q3 = np.percentile(temperature,75)
print('Q3 is :',Q3)
IQR = Q3 - Q1
print('IQR is :',IQR   )
Lower_bound  = Q1 - 1.5*IQR
Upper_bound = Q3 + 1.5*IQR
outliers = temperature[(temperature < Lower_bound) | (temperature > Upper_bound)]
print('outliers are :', outliers)

# normalization

norm_temp = (temperature - temperature.min()) / (temperature.max() - temperature.min())
print('normalized temperature :', norm_temp)

# vectorized operations
celsius_to_fahrenheit = (temperature * 9/5) + 32
print('temperature in fahrenheit :', celsius_to_fahrenheit)

# mean median std

mean_temp = np.mean(temperature)
print('mean temperature is :', mean_temp)
median_temp = np.median(temperature)
print('median temperature is :', median_temp)
std_temp = np.std(temperature)
print('std temperature is :', std_temp)

# moving average 
window_size = 3
moving_avg = np.convolve(temperature, np.ones(window_size)/window_size, mode='valid')
print('moving average :', moving_avg)


