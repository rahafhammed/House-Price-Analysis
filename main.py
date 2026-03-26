import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
df = pd.read_csv('D:/proj data anlysis 1/pythonProject/data/kc_house_data.csv')

# 2. Data Cleaning & Preprocessing
df['date'] = pd.to_datetime(df['date']) # Convert date to datetime
df = df.drop(['id'], axis=1)           # Drop irrelevant column

# 3. Exploratory Data Analysis (EDA)
print("Dataset Head:")
print(df.head())

print("\nDataset Statistics:")
print(df.describe())

# 4. Data Visualization (Price Distribution)
plt.figure(figsize=(10, 6))
sns.histplot(df['price'], bins=50, kde=True)
plt.title('House Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()



# Calculate correlation matrix
corr_matrix = df.corr()

# Plot Heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(corr_matrix, annot=False, cmap='coolwarm')
plt.title('Correlation Heatmap of House Features')
plt.show()

# Print Top Correlations with Price
print("\nTop Correlations with Price:")
print(corr_matrix['price'].sort_values(ascending=False))

# Relationship between Sqft Living and Price
plt.figure(figsize=(10, 6))
sns.scatterplot(x='sqft_living', y='price', data=df)
plt.title('Living Area vs Price')
plt.xlabel('Living Area (sqft)')
plt.ylabel('Price')
plt.show()
# Price distribution based on Number of Bedrooms
plt.figure(figsize=(10, 6))
sns.boxplot(x='bedrooms', y='price', data=df)
plt.title('Price Distribution by Bedrooms')
plt.show()
