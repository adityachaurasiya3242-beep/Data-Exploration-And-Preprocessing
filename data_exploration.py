import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn

df = pd.read_csv(r"C:\Users\Aditya Chaurasiya\Downloads\Data_Exploration_And_Preprocessing\Dataset .csv")
import os

print(os.getcwd())
df.shape

df.isnull().sum()

Missing_Values = (df.isnull().sum() / len(df)) * 100
print('percentage of missing values in each column :')
print(Missing_Values)

df['Cuisines'] = df['Cuisines'].fillna('Unknown')

df.isnull().sum()

df.info()
print(df.dtypes)

print(df['Aggregate rating'].describe())

print(df['Aggregate rating'].value_counts().sort_index())

plt.figure(figsize=(10, 6))
sns.histplot(
    x='Aggregate rating', 
    data=df , 
    bins=40 , 
    kde=True
    )

plt.xticks(np.arange(0 , 5.1 , 0.1))
plt.yticks(np.arange(0 , 2501 , 250))
plt.title('Distribution of Aggregate Rating')
plt.xlabel('Aggregate Rating')
plt.ylabel('Number of Restaurants')
plt.show()