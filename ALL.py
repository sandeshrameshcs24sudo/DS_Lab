import pandas as pd

# Common dataset setup
data = {
    'body-style': ['hardtop', 'hardtop', 'sedan', 'sedan', 'sedan', 'convertible', 'convertible', 'convertible', 'hatchback', 'hatchback', 'hatchback', 'wagon'],
    'drive-wheels': ['rwd', 'rwd', 'fwd', 'fwd', 'fwd', 'rwd', 'rwd', 'fwd', '4wd', '4wd', 'rwd', 'rwd'],
    'price': [16000, 20000, 18000, 22000, 24000, 22000, 28000, 19000, 25000, 27000, 12000, 14000],
    'curb-weight': [2500, 2700, 2750, 2800, 3200, 2900, 3000, 3100, 2200, 2850, 2600, 2300],
    'height': [48, 49, 50, 52, 51, 54, 55, 56, 53, 54, 52, 57],
    'length': [170, 175, 178, 180, 185, 182, 160, 162, 165, 172, 168, 180],
    'horsepower': [130, 135, 180, 125, 140, 150, 90, 95, 110, 150, 160, 120]
}
df = pd.DataFrame(data)

# Exercise 1
grouped = df.groupby('body-style')
print(grouped.groups)
print(grouped.groups.keys())

# Exercise 2
grouped = df.groupby('body-style')
convertible_cars = grouped.get_group('convertible')
print(convertible_cars)

# Exercise 3
grouped = df.groupby('body-style')
result = grouped['price'].agg(['min', 'max', 'mean'])
print(result)

# Exercise 4
grouped = df.groupby('body-style')
total_price = grouped['price'].sum()
print(total_price)

# Exercise 5
grouped = df.groupby('body-style')
first_price = grouped['price'].first()
last_price = grouped['price'].last()
print(first_price)
print(last_price)

# Exercise 6
grouped = df.groupby(['body-style', 'drive-wheels'])
print(grouped.groups)

# Exercise 7
grouped = df.groupby('body-style')
result = grouped.agg({'height': 'min', 'length': 'max', 'price': 'mean'})
print(result)

# Exercise 8
result = df.groupby('body-style').agg(
    min_price=('price', 'min'), 
    max_price=('price', 'max'), 
    average_price=('price', 'mean')
)
print(result)

# Exercise 9
df['new_price'] = df['price'].transform(lambda x: x + (x * 10 / 100))
print(df[['price', 'new_price']])

# Exercise 10
df['average-price'] = df.groupby('body-style')['price'].transform('mean')
print(df[['body-style', 'price', 'average-price']])

# Exercise 11
grouped = df.groupby('body-style')
result = grouped.filter(lambda group: group['price'].mean() > 20000)
print(result[['body-style', 'price']])

# Exercise 12
selected_data = df[['price', 'height', 'curb-weight']]
result = selected_data.agg(['sum', 'min', 'max', 'mean'])
print(result)

# Exercise 13
grouped = df.groupby('body-style')
def price_range(group):
    return group['price'].max() - group['price'].min()
result = grouped.apply(price_range)
print(result)

# Exercise 14
grouped = df.groupby(['body-style', 'drive-wheels'])
result = grouped.agg({'height': 'min', 'length': 'max', 'price': 'mean'})
print(result)

# Exercise 15
table = pd.pivot_table(df, values=['price', 'height', 'length'], index='body-style', aggfunc='mean')
print(table)

# Exercise 16
table = pd.pivot_table(df, values='price', index='body-style', columns='drive-wheels', aggfunc='mean', fill_value=0)
print(table)

# Exercise 17
df['width'] = [64, 65, 63, 66, 67, 60, 61, 62, 65, 66, 68, 67]
table = pd.pivot_table(
    df, 
    values=['price', 'height', 'width'], 
    index=['body-style', 'drive-wheels'], 
    aggfunc={'price': 'mean', 'height': ['min', 'max'], 'width': ['min', 'max']}
)
print(table)

# Exercise 18
grouped = df.groupby('body-style')
result = grouped['price'].agg(min_price='min', max_price='max', average_price='mean')
print(result)
print(result.loc['wagon'])

# Exercise 19
table1 = pd.pivot_table(df, values='price', index='body-style', columns='drive-wheels', aggfunc='mean')
print(table1)
table2 = pd.pivot_table(df, values='price', index='body-style', columns='drive-wheels', aggfunc='mean', fill_value=0)
print(table2)

# Exercise 20
table = pd.pivot_table(df, values='price', index='body-style', columns='drive-wheels', aggfunc='sum', fill_value=0)
print(table)