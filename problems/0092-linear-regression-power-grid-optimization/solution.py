import math
import numpy as np

PI = 3.14159

def power_grid_forecast(consumption_data):
	# 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
	# 2) Perform linear regression on the detrended data.
	# 3) Predict day 15's base consumption.
	# 4) Add the day 15 fluctuation back.
	# 5) Round, then add a 5% safety margin (rounded up).
	# 6) Return the final integer.
	n = len(consumption_data)
	detrended = []
	for i in range(n):
		detrended.append(consumption_data[i] - (10 * math.sin(2*PI * (i+1) / 10)))
	x = list(range(1, n+1))
	x_sum = sum(x)
	y_sum = sum(detrended)
	xy_sum = sum(x[i] * detrended[i] for i in range(n))
	x2_sum = sum(x[i]**2 for i in range(n))

	m = (n * xy_sum - x_sum * y_sum) / (n * x2_sum - x_sum **2)
	b = (y_sum - m * x_sum) / n

	base_15 = m * 15 + b 
	f_15 = 10 * math.sin(2*PI * 15 / 10)
	prediction_15 = base_15 + f_15

	final_15 = math.ceil(1.05 * round(prediction_15))

	return final_15

	
	pass