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

def categorize_rating(rating):

    if rating == 0:
        return 'Not Rated'
    elif rating < 2:
        return 'Poor'
    elif rating < 3:
        return 'Average'
    elif rating < 4:
        return 'Good'
    elif rating < 4.5:
        return 'Very Good'
    else:
        return 'Excellent'


df['Rating Category'] = df['Aggregate rating'].apply(
    categorize_rating
)

print("\nRating Category Counts:")
print(df['Rating Category'].value_counts())

print("\nRating Category Percentages:")
print(df['Rating Category'].value_counts(normalize=True) * 100)

print("\nFinal Dataset Shape:")
print(df.shape)

plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x='Rating Category',
    order=[
        'Not Rated',
        'Poor',
        'Average',
        'Good',
        'Very Good',
        'Excellent'
    ],
    hue='Rating Category',
    palette='viridis',
    legend=False
)

plt.title('Distribution of Restaurant Rating Categories')
plt.xlabel('Rating Category')
plt.ylabel('Number of Restaurants')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

print("\nData Exploration and Preprocessing Completed!")