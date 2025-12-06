import pandas as pd

#importing dataset
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data"
df = pd.read_csv(url, sep=r'\s+', header=None, 
                   names=['mpg', 'cylinders', 'displacement', 'horsepower', 'weight', 
                          'acceleration', 'model_year', 'origin', 'car_name'])

print(df.head())

# printing the summary of these columns
print(df[['cylinders','displacement','horsepower','weight']].describe())

# Missing horsepower values
print("The number of missing horsepower values is:", df['horsepower'].isnull().sum())

# MPG
X = df[['cylinders', 'displacement', 'horsepower', 'weight']]
y = df['mpg']
print(X.head())
print(y.head())

