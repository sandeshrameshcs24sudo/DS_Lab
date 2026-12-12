import pandas as pd
import numpy as np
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
df.head()
p=df["length"]
mean=p.mean()
mode=p.mode()
median=p.median()
print(mean)
print(mode)
print(median)
