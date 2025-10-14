# Pre-defined lists
names = ['United States', 'Australia', 'Japan', 'India', 'Russia', 'Morocco', 'Egypt']
# Import pandas as pd
import pandas as pd
import numpy as np

dr =  [True, False, False, False, True, True, True]
cpc = [809, 731, 588, 18, 200, 70, 45]


# Create dictionary my_dict with three key:value pairs: my_dict
my_dict = {
    'country': names,
    'drives_right': dr,
    'cars_per_cap': cpc
}

# Build a DataFrame cars from my_dict: cars

cars = pd.DataFrame(my_dict)
# Print cars
print(cars)


# Definition of row_labels
row_labels = ['US', 'AUS', 'JPN', 'IN', 'RU', 'MOR', 'EG']


# Specify row labels of cars
cars.index = row_labels

# Print cars again
print(cars)


# Import the cars.csv data: cars
cars = pd.read_csv('cars.csv',index_col = 0)


# Print out cars
print(cars)



# Print out observation for Japan
print(cars.loc['JPN'])

# Print out observations for Australia and Egypt

print(cars.loc[['AUS', 'EG']])


# Import cars data
import pandas as pd
cars = pd.read_csv('cars.csv', index_col = 0)

# Print out drives_right value of Morocco
print(cars.loc['MOR', 'drives_right'])
# Print sub-DataFrame
print(cars.loc[['RU', 'MOR'], ['country', 'drives_right']])





# Extract drives_right column as Series: dr
dr = cars['drives_right'] 

# Use dr to subset cars: sel
sel = cars[dr]

# Print sel
print(sel)






cpc = cars['cars_per_cap']
between = np.logical_and(cpc > 10, cpc < 80)
medium = cars[between]



# Print medium
print(medium)